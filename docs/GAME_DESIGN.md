# Game Design Document — Thiết kế trò chơi
[← README](../README.md) · [Kiến trúc](TECHNICAL_ARCHITECTURE.md) · [Mô hình kinh doanh](BUSINESS_SIMULATION.md)

## Tổng quan
Little Flower Shop là game quản lý 2D, chơi trực tiếp trên trình duyệt. Trải nghiệm hướng tới sự nhẹ nhàng, sáng tạo và học kinh doanh qua hành động. Chủ tiệm, thú cưng, không gian bốn mùa và các công việc thủ công tạo nên bản sắc riêng.

**English summary:** Manage a little florist shop, make products, care for a creative environment, and observe the consequences of daily simulated business decisions.

Phạm vi tài liệu là source Playtest 02 tại commit `ffb27b3`; không mô tả tính năng chưa được lập trình như đã hoàn thành.

## Vòng lặp
![Gameplay flow](../diagrams/gameplay-loop.png)

1. Lần đầu: chọn ngôn ngữ, đặt tên tiệm (tối đa 28 ký tự) và tên chủ tiệm (24 ký tự), nhập giờ mở và đóng cùng ngày.
2. Khi tiệm đóng: chỉnh giá, nhập kho, làm sản phẩm, chuẩn bị chương trình marketing.
3. Trước giờ mở 90 phút game, chủ tiệm đến và thực hiện chuỗi dọn dẹp, sắp xếp hoa và treo biển.
4. Đến giờ mở, nếu chuẩn bị xong và có hàng, khách bắt đầu đến. Khách tự chọn nhóm sản phẩm và có thể cần tư vấn.
5. Nếu khách quyết định mua và có hàng chưa được giữ chỗ, họ mang hoa tới khu gói. Chủ tiệm lần lượt tư vấn, gói, cho vào túi và tính tiền.
6. Khi đóng cửa, khách chưa vào bị bỏ qua; khách trong tiệm tiếp tục xử lý. Ledger tổng kết ngày, cộng số ngày.
7. Xem kết quả, điều chỉnh quyết định cho ngày sau. Xưởng hoa và Moon Garden là trải nghiệm phụ trợ.

## Điều khiển

| Tương tác | Hành động |
|---|---|
| Click vị trí hợp lệ trên sàn | Di chuyển chủ tiệm |
| Phím mũi tên hoặc WASD | Di chuyển theo hướng; không hoạt động khi modal mở hoặc đang nhập |
| Click khách có yêu cầu hỗ trợ | Ưu tiên tác vụ của khách trong hàng chờ |
| Thanh công cụ | Products, Stock, Marketing, Ledger, Challenge, Flower Studio, Gift Studio, Garden |
| Bảng cài đặt | Tên, giờ mở/đóng, đồng hồ thực/chạy thử, kết thúc sớm |
| Nút EN / VI | Đổi ngôn ngữ |
| Nút reset | Xác nhận đặt lại tiến độ shop; giữ Moon Garden |

## Thế giới và không gian
- Thiết kế cảnh cửa hàng dạng minh họa, có quầy gói, thanh toán, kệ bày, cửa sổ và cảnh ngoài trời. File cảnh thực tế là [florist-front-rack.png](../florist-front-rack.png).
- Đồng hồ gồm đêm khuya (23:00–03:59), rạng sáng (04:00–04:59), bình minh (05:00–06:59), sáng (07:00–10:59), trưa (11:00–13:59), chiều (14:00–16:59), hoàng hôn (17:00–18:59), tối (19:00–22:59).
- Chạy thử từ 03:00, tăng 2 phút game mỗi giây khi trang hiển thị và không tạm dừng.
- Theo mặc định, mỗi 7 ngày shop đổi mùa; thời tiết có chu kỳ xác định theo mùa và thứ tự ngày. Người chơi có thể chọn mùa/thời tiết thủ công.
- Bốn trạng thái thời tiết: trời quang, nắng gắt, mưa, tuyết. Thay đổi ánh sáng, cảnh quan, hiệu ứng và sinh hoạt thú cưng; chưa tác động doanh số.
- Mochi (mèo) và Mây (chó) có pose ngồi, đứng, đi, ngủ, ăn, uống; hành vi dựa trên nhu cầu nội bộ, thời gian và khí hậu. Hiện không có UI ra lệnh trực tiếp cho thú cưng.

## Hệ thống sáng tạo
### Flower Studio / Xưởng hoa
Có 3 chậu ươm và 4 loại hoa: mẫu đơn, cẩm chướng, tulip, hoa baby. Gieo hạt mất xu, tưới để bắt đầu thời gian lớn (22,5 giây), thu hoạch được 3 cành. Phối 3–8 cành, chọn một trong ba màu giấy và ruy băng. Giá làm bó là 5 xu, thêm 1 đơn vị bouquet vào kho; giá vốn sản phẩm được tính lại theo bình quân có trọng số. Xưởng khóa khi đang có phiên bán hàng.

### Gift Studio / Xưởng quà
Nến thơm (6,5 giây): chọn mùi oải hương, hoa hồng, vani và màu lọ. Thiệp (4 giây): chọn họa tiết trăng, hoa, sao và màu giấy. Trừ giá vốn khi bắt đầu; thêm một sản phẩm vào kho khi hoàn thành. Mỗi lần chỉ có một công việc làm quà.

### Moon Garden / Khu vườn học tập
Chọn hạt, môn/hoạt động học và thời lượng 1–180 phút (gợi ý 15/25/50). Đồng hồ đếm ngược hỗ trợ tạm dừng, tiếp tục và kết thúc sớm. Hoàn thành một phiên thêm một cây vào bộ sưu tập. Đây là phiên học độc lập, không phải khu vườn vật lý để sản xuất hàng bán. Tiến độ vườn được lưu riêng.

## Hệ thống kinh doanh
Người chơi bắt đầu với 2.500 xu, mức hài lòng 85%, ngày 1, năm nhóm hàng. Giá bán, marketing và hàng tồn kho ảnh hưởng đến xác suất mua và doanh thu. Tư vấn hỗ trợ mức hài lòng của giao dịch thành công. Challenge 01 là bài tập số dư đảm phí với thưởng một lần 50 xu. Chi tiết số liệu tại [Business Simulation](BUSINESS_SIMULATION.md).

## Phạm vi chưa có
Chưa có nhân viên tuyển dụng độc lập, shipper, mở rộng nhiều cửa hàng, mua bán thật, backend tài khoản, phân tích dự báo bằng ML, khu vườn sản xuất quy mô lớn. Xem [Roadmap](../ROADMAP.md) — các hạng mục này chỉ là định hướng.
