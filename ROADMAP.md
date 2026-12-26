# Development Roadmap — Lộ trình phát triển
[← README](README.md)

Trạng thái được phân loại theo source `ffb27b3`. Không đặt ngày hoàn thành nếu chưa có kế hoạch xác nhận.

## Phase 1 — Playable foundation (đã có trong source)
- [x] Không gian cửa hàng, asset gốc, nhân vật và thú cưng.
- [x] Website tĩnh, giao diện EN/VI, tùy chỉnh tên và lịch.
- [x] Chu kỳ ánh sáng, mùa, thời tiết và chuyển động.
- [x] Sản phẩm, kho, định giá, marketing, khách hàng và sổ kết quả.
- [x] Xưởng hoa, xưởng quà, challenge, Moon Garden.

Các dấu tick xác nhận hiện diện trong mã nguồn, không hàm ý đã vượt qua toàn bộ playtest.

## Phase 2 — Chất lượng trải nghiệm (đề xuất)
- [ ] Test luồng setup, giao dịch, reset, reload, responsive.
- [ ] Tối ưu tải PNG và animation mà không thay đổi phong cách minh họa.
- [ ] Kiểm thử trạng thái khách khi đóng/mở và khôi phục phiên.
- [ ] Tách logic và cấu trúc dữ liệu theo module, bổ sung test đơn vị.
- [ ] Chụp gameplay thật và cập nhật hướng dẫn người chơi.

## Phase 3 — Business Analytics & Learning (đề xuất)
- [ ] Ghi log giao dịch có schema/version; xuất CSV.
- [ ] Dashboard qua ngày: visits, conversion, revenue, margin, stockout, satisfaction.
- [ ] Business case theo kịch bản giá bán, chiến dịch, tồn kho.
- [ ] So sánh kịch bản mô phỏng có seed cố định, đánh giá hiệu quả marketing.
- [ ] Dự báo nhu cầu baseline và đánh giá out-of-sample trên dữ liệu giả lập.

## Phase 4 — Mở rộng (ý tưởng dài hạn)
- [ ] Khu vườn sản xuất phía sau, liên kết mùa và nguyên liệu.
- [ ] Nhân viên, giao hàng, quản lý nhiều khu trưng bày.
- [ ] Báo cáo tài chính nâng cao, mục tiêu cấp độ.
- [ ] Tùy chọn export/import save hoặc đồng bộ đám mây nếu có cơ chế bảo mật.

Không cam kết timeline hay tính thương mại; ưu tiên gameplay ổn định trước khi mở rộng.
