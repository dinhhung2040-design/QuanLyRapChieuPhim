-- CSDL SQLite cho Hệ thống Quản lý Rạp chiếu phim (Cinestar Huế - INF84333)
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS movies (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    genre TEXT NOT NULL,
    duration INTEGER NOT NULL CHECK (duration > 0),
    rating TEXT NOT NULL,
    director TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'Đang chiếu'
);

CREATE TABLE IF NOT EXISTS rooms (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    rows_count INTEGER NOT NULL DEFAULT 5,
    cols_count INTEGER NOT NULL DEFAULT 8
);

CREATE TABLE IF NOT EXISTS showtimes (
    id TEXT PRIMARY KEY,
    movie_id TEXT NOT NULL,
    room_id TEXT NOT NULL,
    show_date TEXT NOT NULL,
    start_time TEXT NOT NULL,
    price_base INTEGER NOT NULL DEFAULT 50000,
    FOREIGN KEY (movie_id) REFERENCES movies(id) ON DELETE CASCADE,
    FOREIGN KEY (room_id) REFERENCES rooms(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS customers (
    id TEXT PRIMARY KEY,
    full_name TEXT NOT NULL,
    phone TEXT NOT NULL UNIQUE,
    registered_at TEXT NOT NULL,
    points INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS invoices (
    id TEXT PRIMARY KEY,
    showtime_id TEXT NOT NULL,
    customer_id TEXT,
    ticket_total INTEGER NOT NULL,
    combo_total INTEGER NOT NULL DEFAULT 0,
    discount INTEGER NOT NULL DEFAULT 0,
    grand_total INTEGER NOT NULL,
    staff_username TEXT NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY (showtime_id) REFERENCES showtimes(id) ON DELETE CASCADE,
    FOREIGN KEY (customer_id) REFERENCES customers(id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    showtime_id TEXT NOT NULL,
    invoice_id TEXT NOT NULL,
    seat_code TEXT NOT NULL,
    seat_price INTEGER NOT NULL,
    UNIQUE(showtime_id, seat_code),
    FOREIGN KEY (showtime_id) REFERENCES showtimes(id) ON DELETE CASCADE,
    FOREIGN KEY (invoice_id) REFERENCES invoices(id) ON DELETE CASCADE
);

INSERT OR IGNORE INTO rooms (id, name, rows_count, cols_count) VALUES
('P1', 'Phòng 01 (2D)', 5, 8),
('P2', 'Phòng 02 (3D)', 5, 8),
('P3', 'Phòng 03 (IMAX)', 5, 8);

INSERT OR IGNORE INTO movies (id, title, genre, duration, rating, director, status) VALUES
('M1', 'Mưa Đỏ', 'Lịch sử, Hành động', 124, 'T16', 'Đặng Thái Huyền', 'Đang chiếu'),
('M2', 'Doraemon: Bản Giao Hưởng', 'Hoạt hình, Gia đình', 115, 'P', 'Imai Kazuaki', 'Đang chiếu'),
('M3', 'Đào, Phở và Piano', 'Tâm lý, Lịch sử', 100, 'T13', 'Phi Tiến Sơn', 'Đang chiếu');

INSERT OR IGNORE INTO showtimes (id, movie_id, room_id, show_date, start_time, price_base) VALUES
('ST1', 'M1', 'P1', '2026-12-23', '09:00', 50000),
('ST2', 'M1', 'P1', '2026-12-23', '14:00', 50000),
('ST3', 'M2', 'P2', '2026-12-23', '10:30', 50000);

INSERT OR IGNORE INTO customers (id, full_name, phone, registered_at, points) VALUES
('KH01', 'Nguyễn Văn An', '0905111222', '2026-10-12', 140),
('KH02', 'Trần Thị Bình', '0914333444', '2026-11-05', 230);
