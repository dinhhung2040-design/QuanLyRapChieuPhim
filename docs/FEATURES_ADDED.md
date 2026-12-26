# Các chức năng nghiệp vụ được bổ sung

## 1. Quản lý phòng chiếu
- Tạo và xóa phòng chiếu.
- Cấu hình số hàng ghế và số ghế mỗi hàng.
- Không cho xóa phòng đang có suất chiếu.
- Sơ đồ ghế bán vé sử dụng cấu hình phòng thay vì cố định 5x8.

## 2. Quản lý nhân viên
- Tạo tài khoản, mật khẩu và vai trò.
- Hai vai trò: Quản lý và Nhân viên bán vé.
- Khóa/mở khóa tài khoản.
- Nhân viên bán vé không truy cập được màn hình Quản trị rạp.

## 3. Quản lý combo và tồn kho
- Thêm combo/sản phẩm, giá và số lượng tồn.
- Kiểm tra tồn kho trước khi xác nhận bán.
- Trừ kho sau khi bán thành công.
- Hoàn kho khi hủy hóa đơn.

## 4. Quản lý khuyến mãi
- Tạo mã giảm giá theo phần trăm.
- Thiết lập thời gian hiệu lực và trạng thái bật/tắt.
- Áp dụng mã trong màn hình bán vé.
- Kiểm tra mã, trạng thái và thời hạn trước khi áp dụng.

## 5. Hoàn tác giao dịch hủy vé
- Trả ghế về trạng thái trống.
- Hoàn lại số lượng combo.
- Điều chỉnh lại điểm thành viên đã cộng từ hóa đơn.

## Giới hạn còn lại
- Dữ liệu nghiệp vụ trên giao diện vẫn dùng localStorage; chưa đồng bộ SQLite/API.
- Mật khẩu demo lưu dạng văn bản trong localStorage, không dùng cho môi trường thực tế.
- Chưa có tích hợp cổng thanh toán, gửi email/SMS, quản lý ca làm và chấm công.

## Bổ sung đợt 2 – Nghiệp vụ đặt vé và vận hành

1. **Đặt vé trực tuyến (mô phỏng):** tạo yêu cầu đặt vé theo suất chiếu, nhập ghế và thông tin khách; kiểm tra ghế đã bán và cấu hình phòng; lưu trạng thái chờ thanh toán.
2. **Thanh toán/xác nhận:** nhân viên xác nhận thanh toán yêu cầu đặt vé; hệ thống kiểm tra ghế lần cuối, ghi nhận giao dịch mô phỏng và phát hành hóa đơn.
3. **Vé điện tử và QR:** danh sách vé đã phát hành; tạo QR chứa mã vé, suất chiếu và ghế; xem và in vé. QR sử dụng thư viện QRCode.js tải từ CDN.
4. **Hủy vé/hoàn tiền:** hủy hóa đơn giữ lịch sử, hoàn ghế, cập nhật trạng thái thanh toán thành Đã hoàn tiền và cập nhật yêu cầu đặt vé trực tuyến liên quan.
5. **Ca làm nhân viên:** phân ca theo nhân viên, ngày và ca Sáng/Chiều/Tối; xem và xóa lịch phân ca.
6. **Nhà cung cấp/nhập hàng:** thêm nhà cung cấp; ghi nhận phiếu nhập theo sản phẩm combo; tự động tăng tồn kho và lưu lịch sử nhập.
7. **Chi phí vận hành:** ghi nhận khoản chi theo ngày, xem danh sách và tổng chi phí.
8. **Đánh giá phim:** khách nhập tên, chọn phim, chấm 1–5 sao và nhận xét; lưu và hiển thị danh sách đánh giá.

### Phạm vi và giới hạn
- Các nghiệp vụ đợt này tiếp tục dùng `localStorage`, phù hợp bản demo chạy trên một trình duyệt; chưa đồng bộ SQLite Backend hoặc nhiều thiết bị.
- Thanh toán là **mô phỏng xác nhận giao dịch**, chưa kết nối cổng thanh toán thật (VNPay/MoMo/thẻ ngân hàng).
- Đặt vé trực tuyến hiện là luồng mô phỏng trong màn hình vận hành, chưa phải website khách hàng tự truy cập công khai.
- QR vé được tạo ở trình duyệt qua QRCode.js CDN; cần Internet để tải thư viện.
- Hủy vé ghi nhận trạng thái hoàn tiền trong hệ thống, chưa thực hiện chuyển tiền qua ngân hàng/cổng thanh toán.
