"""Backend REST API + Static Server (zero-dependency Python stdlib + SQLite) cho CinemaManagementSystem."""
import json
import os
import sqlite3
from datetime import datetime
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from services.cinema_service import (
    calculate_booking_totals,
    check_showtime_overlap,
    get_seat_price,
    validate_seat_booking,
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database", "cinema.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "database", "schema.sql")
STATIC_DIR = os.path.join(BASE_DIR, "static")


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
            conn.executescript(f.read())
        conn.commit()


def query_db(sql, params=(), one=False):
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.execute(sql, params)
        rows = [dict(r) for r in cur.fetchall()]
        return rows[0] if (one and rows) else (None if one else rows)


class CinemaHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=STATIC_DIR, **kwargs)

    def _send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self):
        length = int(self.headers.get("Content-Length", 0))
        return json.loads(self.rfile.read(length).decode("utf-8")) if length else {}

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/v1/movies":
            return self._send_json(query_db("SELECT * FROM movies"))
        if path == "/api/v1/showtimes":
            return self._send_json(query_db("SELECT * FROM showtimes ORDER BY show_date, start_time"))
        if path.startswith("/api/v1/showtimes/") and path.endswith("/seats"):
            st_id = path.split("/")[4]
            sold = [r["seat_code"] for r in query_db("SELECT seat_code FROM tickets WHERE showtime_id = ?", (st_id,))]
            return self._send_json({"showtime_id": st_id, "sold_seats": sold})
        if path == "/api/v1/customers":
            return self._send_json(query_db("SELECT * FROM customers"))
        if path == "/api/v1/invoices":
            return self._send_json(query_db("SELECT * FROM invoices ORDER BY created_at DESC"))
        if path == "/api/v1/reports/revenue":
            rows = query_db("SELECT substr(created_at, 1, 10) AS date, SUM(grand_total) AS revenue, COUNT(*) AS invoices FROM invoices GROUP BY date ORDER BY date")
            return self._send_json(rows)
        return super().do_GET()

    def do_POST(self):
        path = urlparse(self.path).path
        data = self._read_json()
        if path == "/api/v1/movies":
            with sqlite3.connect(DB_PATH) as conn:
                conn.execute(
                    "INSERT INTO movies (id, title, genre, duration, rating, director, status) VALUES (?, ?, ?, ?, ?, ?, ?)",
                    (data["id"], data["title"], data["genre"], int(data["duration"]), data["rating"], data["director"], data.get("status", "Đang chiếu")),
                )
            return self._send_json({"status": "created"}, 201)

        if path == "/api/v1/showtimes":
            movies = {r["id"]: r["duration"] for r in query_db("SELECT id, duration FROM movies")}
            existing = query_db("SELECT * FROM showtimes")
            conflict, reason = check_showtime_overlap(existing, movies, data)
            if conflict:
                return self._send_json({"error": reason}, 409)
            with sqlite3.connect(DB_PATH) as conn:
                conn.execute(
                    "INSERT INTO showtimes (id, movie_id, room_id, show_date, start_time, price_base) VALUES (?, ?, ?, ?, ?, ?)",
                    (data["id"], data["movie_id"], data["room_id"], data["show_date"], data["start_time"], int(data.get("price_base", 50000))),
                )
            return self._send_json({"status": "created"}, 201)

        if path == "/api/v1/bookings":
            st_id = data["showtime_id"]
            seats = data.get("seats", [])
            st = query_db("SELECT * FROM showtimes WHERE id = ?", (st_id,), one=True)
            if not st:
                return self._send_json({"error": "Không tìm thấy suất chiếu."}, 404)
            sold = [r["seat_code"] for r in query_db("SELECT seat_code FROM tickets WHERE showtime_id = ?", (st_id,))]
            ok, err = validate_seat_booking(seats, sold)
            if not ok:
                return self._send_json({"error": err}, 400)
            cust_id = data.get("customer_id") or None
            cust = query_db("SELECT * FROM customers WHERE id = ?", (cust_id,), one=True) if cust_id else None
            totals = calculate_booking_totals(seats, st["price_base"], data.get("combos", {}), cust["points"] if cust else 0)
            inv_id = f"HD{datetime.now().strftime('%Y%m%d%H%M%S')}"
            with sqlite3.connect(DB_PATH) as conn:
                conn.execute(
                    "INSERT INTO invoices (id, showtime_id, customer_id, ticket_total, combo_total, discount, grand_total, staff_username, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (inv_id, st_id, cust_id, totals["ticket_total"], totals["combo_total"], totals["discount"], totals["grand_total"], data.get("staff", "staff"), datetime.now().isoformat()),
                )
                for seat in seats:
                    conn.execute(
                        "INSERT INTO tickets (showtime_id, invoice_id, seat_code, seat_price) VALUES (?, ?, ?, ?)",
                        (st_id, inv_id, seat, get_seat_price(seat, st["price_base"])),
                    )
                if cust:
                    conn.execute("UPDATE customers SET points = points + ? WHERE id = ?", (totals["points_earned"], cust_id))
            return self._send_json({"invoice_id": inv_id, **totals}, 201)

        return self._send_json({"error": "Endpoint không tồn tại."}, 404)


if __name__ == "__main__":
    init_db()
    port = int(os.environ.get("PORT", 8000))
    print(f"Cinestar Hue running at http://127.0.0.1:{port}")
    ThreadingHTTPServer(("0.0.0.0", port), CinemaHandler).serve_forever()
