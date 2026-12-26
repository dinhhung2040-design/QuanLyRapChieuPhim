## CinemaManagementSystem — Hệ thống Quản lý Rạp chiếu phim (Cinestar Huế)

## Giới thiệu

- Nhóm: Nhóm lẻ
- Đề tài: Quản lý rạp chiếu phim
- Mô tả: Phần mềm hỗ trợ nhân viên bán vé tại quầy và quản lý rạp phim tự động hóa quy trình vận hành. Các chức năng chính gồm: đăng nhập phân quyền (Quản lý/Nhân viên), quản lý phim và phòng chiếu (cấu hình số hàng/cột ghế linh hoạt), sắp xếp lịch chiếu tự động chống trùng phòng (+15 phút dọn phòng), sơ đồ ghế động, bán vé kèm combo/tồn kho/mã khuyến mãi, đặt vé trực tuyến mô phỏng kèm vé điện tử QR, hủy vé hoàn ghế/hoàn tiền, quản lý khách hàng tích điểm, ca làm nhân viên, nhà cung cấp/nhập hàng, chi phí vận hành, đánh giá phim và báo cáo doanh thu ngày/tháng có xuất CSV.
- Công nghệ: Python 3 (REST API `http.server` + `unittest` AAA), SQLite, HTML/CSS/JavaScript (Tailwind CSS, Chart.js, Lucide Icons, QRCode.js), GitHub Actions CI. (Bản mở rộng trên giao diện lưu trữ tạm bằng `localStorage`.)
- Link Jira:https://dinhhung2040.atlassian.net/jira/software/projects/QLRCP/boards/3/backlog?atlOrigin=eyJpIjoiMjE3ODcwNzY5ZjQ3NDU1MThiODk0ZTUzZGY5MDQ5OTEiLCJwIjoiaiJ9
## Cài đặt và chạy

1. Yêu cầu: Python 3.10 trở lên (không cần cài thêm thư viện ngoài; xem giao diện cần mạng Internet để tải CDN).
2. Cài thư viện: không cần
3. Tạo cơ sở dữ liệu: Tự động khởi tạo SQLite từ file `database/schema.sql` khi chạy `app.py`.
4. Chạy chương trình:
   - Khởi chạy web: `python app.py` (truy cập `http://127.0.0.1:8000`)
   - Chạy kiểm thử đơn vị (Unit Test - AAA): `python -m unittest discover -s tests -v`
5. Tài khoản dùng thử:
   - Quản lý: `admin` / `123`
   - Nhân viên bán vé: `staff` / `123`

## Thành viên

| Mã SV | Họ và tên | GitHub | Email commit | Vai trò |
|---|---|---|---|---|
| 23S1020023 | Nguyễn Đình Hùng |[ dinhhung2040-design](https://github.com/dinhhung2040-design/QuanLyRapChieuPhim) | dinhhung2040@gmail.com | Nhóm trưởng (Thực hiện độc lập) |

## Phân công và đóng góp

| Mã SV | Họ và tên | Nhiệm vụ chính | PR tiêu biểu | Đóng góp (%) |
|---|---|---|---|---|
| 23S1020023 | Nguyễn Đình Hùng | Khảo sát, thiết kế ERD/Backlog, xây dựng Backend API/SQLite, Giao diện Web đầy đủ chức năng quản trị & vận hành, Unit Test (AAA) và cấu hình GitHub Actions CI | #1 | 100 |

Ghi chú: Không có.
