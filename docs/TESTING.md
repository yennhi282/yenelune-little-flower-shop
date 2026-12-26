# Testing & limitations — Kiểm thử và giới hạn
[← README](../README.md)

## Kiểm tra snapshot khi soạn tài liệu
- Archive có commit `ffb27b3f1284a69d631fd5cf1dab3b3ced1b8bbd`, 37 file (32 PNG và 5 file còn lại).
- JavaScript nội tuyến trích từ index.html vượt qua `node --check` (kiểm tra cú pháp).
- Đọc mã nguồn để đối chiếu tính năng, quy tắc tính toán, storage keys và nguồn ảnh.
- Kiểm tra đường dẫn ảnh PNG tham chiếu trực tiếp; các ảnh theo mùa được kiểm tra theo danh sách filename.
- Không thay đổi index.html hoặc hình ảnh gốc trong gói documentation.

**Giới hạn kiểm thử:** Chromium trên môi trường soạn tài liệu không có executable thực thi; lần thử chụp màn hình tự động không chạy được. Chưa xác nhận runtime, giao diện mobile, kết quả giao dịch thực, deployment hoặc các thao tác dưới đây trên trình duyệt. Các mục sau là checklist cần chạy, không phải kết quả pass.

## Checklist playtest (fresh local origin)
- [ ] Mở game: setup hiện, chọn VI/EN, tên và giờ hợp lệ. Giờ đóng <= giờ mở phải bị từ chối.
- [ ] Xác minh tên, cài đặt và tiến độ vẫn còn sau reload.
- [ ] Chọn từng pha ngày/đêm, bốn mùa và thời tiết; cảnh, thú cưng, hiệu ứng hiển thị.
- [ ] Di chuyển chủ tiệm bằng click, WASD/phím mũi tên; tránh vật cản.
- [ ] Chỉnh giá, nhập 5 sản phẩm; tiền và tồn kho thay đổi đúng.
- [ ] Đăng ký Moon Mail 60 xu; không trừ hai lần trong cùng lượt.
- [ ] Xưởng hoa: gieo, tưới, đợi, thu hoạch, làm bó 3–8 cành, kiểm tra tăng stock.
- [ ] Xưởng quà: làm nến/thiệp, kiểm tra giảm xu, tăng tồn kho sau hoàn thành.
- [ ] Mở tiệm bằng đồng hồ chạy thử; khách vào, chọn hàng, tư vấn, gói và thanh toán.
- [ ] Chốt ngày: revenue, COGS, overhead, marketing, profit nhất quán; stock không âm.
- [ ] Challenge: chọn 165, nhận 50 xu một lần; trả lời lại không thưởng lần nữa.
- [ ] Moon Garden: bắt đầu, tạm dừng, tiếp tục, hoàn thành; reset tiệm không xóa vườn.
- [ ] DevTools Console/Network: không có lỗi runtime hoặc thiếu ảnh.
- [ ] Mở trên màn hình nhỏ; kiểm tra khả năng chạm toolbar/modal và đọc chữ.
- [ ] Kiểm tra domain Vercel sau lần push thực tế.

## Hạn chế dự án
Chưa có test suite tự động được commit. Browser storage có thể mất khi xóa dữ liệu/đổi domain; không có đăng nhập hay cloud sync. Source single-file thuận tiện phát hành nhưng khó bảo trì khi mở rộng. UI minh họa và số liệu hoàn toàn giả lập. Khi phát hành công khai cần kiểm tra quyền sử dụng asset và secret trong toàn bộ lịch sử Git; lần grep theo từ khóa không phải security audit hoàn chỉnh.
