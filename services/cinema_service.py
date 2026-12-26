"""Business logic layer (Services) cho Hệ thống Quản lý Rạp chiếu phim (INF84333)."""
from typing import Dict, List, Optional, Tuple

CLEANING_BUFFER_MIN = 15

COMBOS_CATALOG = {
    "CB1": {"name": "Combo Bắp Ngọt + 1 Nước", "price": 65000},
    "CB2": {"name": "Combo Đôi (1 Bắp Lớn + 2 Nước)", "price": 95000},
    "CB3": {"name": "Nước Ngọt Ly Lớn", "price": 30000},
}


def get_seat_type(seat_code: str) -> str:
    row = seat_code[:1].upper()
    if row == "D":
        return "VIP"
    if row == "E":
        return "COUPLE"
    return "STANDARD"


def get_seat_price(seat_code: str, base_price: int = 50000) -> int:
    seat_type = get_seat_type(seat_code)
    if seat_type == "VIP":
        return base_price + 20000
    if seat_type == "COUPLE":
        return base_price * 2 + 10000
    return base_price


def time_to_minutes(hhmm: str) -> int:
    h, m = map(int, hhmm.split(":"))
    return h * 60 + m


def check_showtime_overlap(
    existing_showtimes: List[Dict],
    movies_duration_map: Dict[str, int],
    candidate: Dict,
    buffer_min: int = CLEANING_BUFFER_MIN,
) -> Tuple[bool, str]:
    """Kiểm tra suất chiếu mới có trùng phòng & khung giờ (kèm 15 phút dọn phòng) hay không."""
    cand_movie = candidate["movie_id"]
    if cand_movie not in movies_duration_map:
        return True, "Không tìm thấy thông tin phim."

    cand_start = time_to_minutes(candidate["start_time"])
    cand_end = cand_start + movies_duration_map[cand_movie] + buffer_min

    for st in existing_showtimes:
        if st.get("id") == candidate.get("id"):
            continue
        if st["room_id"] != candidate["room_id"] or st["show_date"] != candidate["show_date"]:
            continue
        st_start = time_to_minutes(st["start_time"])
        st_end = st_start + movies_duration_map.get(st["movie_id"], 120) + buffer_min
        if cand_start < st_end and st_start < cand_end:
            return True, f"Trùng lịch phòng {st['room_id']} với suất {st['id']} ({st['start_time']})."
    return False, ""


def validate_seat_booking(seats: List[str], sold_seats: List[str]) -> Tuple[bool, str]:
    """Kiểm tra danh sách ghế hợp lệ và không trùng ghế đã bán."""
    if not seats:
        return False, "Vui lòng chọn ít nhất 1 ghế."
    duplicated = [s for s in seats if s in sold_seats]
    if duplicated:
        return False, f"Ghế đã được bán: {', '.join(duplicated)}."
    return True, ""


def calculate_booking_totals(
    seats: List[str],
    base_price: int,
    combos: Optional[Dict[str, int]] = None,
    customer_points: int = 0,
) -> Dict[str, int]:
    """Tính tiền vé, tiền combo, giảm giá theo hạng thành viên và điểm tích lũy."""
    combos = combos or {}
    ticket_total = sum(get_seat_price(code, base_price) for code in seats)
    combo_total = sum(
        COMBOS_CATALOG[cid]["price"] * max(0, int(qty))
        for cid, qty in combos.items()
        if cid in COMBOS_CATALOG
    )

    if customer_points >= 200:
        discount = round(ticket_total * 0.10)
    elif customer_points >= 100:
        discount = round(ticket_total * 0.05)
    else:
        discount = 0

    grand_total = max(0, ticket_total + combo_total - discount)
    points_earned = grand_total // 10000
    return {
        "ticket_total": ticket_total,
        "combo_total": combo_total,
        "discount": discount,
        "grand_total": grand_total,
        "points_earned": points_earned,
    }
