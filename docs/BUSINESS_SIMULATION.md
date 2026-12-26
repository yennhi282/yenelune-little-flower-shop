# Business Simulation — Mô hình kinh doanh
[← README](../README.md) · [Game Design](GAME_DESIGN.md)

Mục tiêu giáo dục: quan sát các đánh đổi giữa giá bán, khả năng mua, tồn kho, marketing, phục vụ, dòng xu và lợi nhuận hoạt động.

**English summary:** The game uses transparent, fictional simulation rules to illustrate retail decisions. It does not fit a model to real customer data or predict actual business performance.

## Trạng thái ban đầu (fresh save)

| Sản phẩm | Giá vốn c | Giá bán p | Tồn kho | Giá tham chiếu p* |
|---|---:|---:|---:|---:|
| Petal Bouquet / Bó hoa | 65 | 110 | 6 | 110 |
| Potted Peony / Chậu mẫu đơn | 42 | 75 | 6 | 75 |
| Flower Basket / Giỏ hoa | 80 | 135 | 6 | 135 |
| Scented Candle / Nến thơm | 30 | 55 | 5 | 55 |
| Greeting Card / Thiệp | 8 | 18 | 8 | 18 |

Tổng tồn kho mặc định: 31 đơn vị; 2.500 xu, happiness 85%, ngày 1. Đơn vị là xu giả lập. Giá vốn và tồn kho có thể thay đổi theo hoạt động sản xuất và nhập hàng.

## Công thức đang được dùng trong live simulation
### Giá và biên lợi nhuận
Giá bán do người chơi đặt thông qua slider từ giá vốn tới 2 lần giá tham chiếu (tại thời điểm panel dựng).

- Lãi đơn vị = p − c.
- Biên lợi nhuận gộp đơn vị (%) = 100 × (p − c) / p, làm tròn trên UI.

### Lượng khách và quyết định mua
`createLiveSession()`: số khách ban đầu = round(12 × m), trong đó m = 1,4 nếu đã đăng ký marketing, ngược lại m = 1. Tương ứng 17 và 12 khách. Phiên theo lịch có thể thêm nhóm 3 khách khi đủ điều kiện, còn hàng và chưa đến giờ đóng.

Loại sản phẩm mỗi khách được lấy ngẫu nhiên từ phân phối thiết kế (5 sản phẩm: 33%, 24%, 19%, 13%, 11%). Đây là tham số mô phỏng, không phải ước lượng nhu cầu thị trường.

Với hàng còn tồn khả dụng:

```text
P(mua) = clamp(0.83 - 0.86 × (p / p* - 1), 0.12, 0.98)
```

Trong đó clamp giới hạn kết quả trong khoảng chỉ định. Nếu roll ngẫu nhiên không vượt xác suất và còn tồn kho chưa đặt trước, khách có thể chọn hàng. Không mua nếu hết hàng hoặc quá đắt theo roll. Giá và giá vốn tại thời điểm lấy hàng được ghi nhận khi checkout. Ví dụ (p* = 75): giá 75 cho xác suất 83%; giá 90 cho 65,8%; giá 60 cho giá trị trước clamp 100,2%, bị giới hạn 98%.

Không có hồi quy được huấn luyện hoặc độ co giãn giá đo từ dữ liệu thực.

### Dòng tiền, tồn kho và kết quả ngày
- Nhập 5 đơn vị: xu giảm 5 × c; tồn kho tăng 5.
- Marketing: trừ 60 xu khi đăng ký; chi phí được ghi vào kết quả phiên tiếp theo.
- Bán: xu += số lượng × giá đã chọn; giảm tồn; cộng doanh thu và giá vốn tương ứng.
- Đóng ngày: trừ chi phí cố định 35 xu; tổng hợp ledger.

```text
Revenue = tổng doanh thu từng giao dịch
COGS = tổng giá vốn hàng đã bán
Operating profit = Revenue - COGS - 35 - Marketing cost
```

Xu là dòng tiền trong game: nhập kho và marketing đã trừ tiền trước, do đó không trừ COGS hoặc marketing lần nữa lúc đóng ngày. Lợi nhuận kế toán trong ledger là phép tính riêng.

### Happiness
Giao dịch thành công: clamp(90 − 38 × (giá trả / giá tham chiếu − 1) + 8 nếu được hỗ trợ, 48, 100). Không mua do hết hàng: 55; do giá: 67. Happiness sau ngày là trung bình điểm của các khách đã xử lý, làm tròn (giữ giá trị cũ nếu không có điểm).

### Chi phí sản phẩm thủ công
Xưởng hoa: 1 hạt cho 3 cành; giá vốn ước tính bó tự làm = 5 + tổng(số cành loại i × giá hạt loại i / 3). Giá vốn bình quân mới của bouquet được làm tròn khi tăng tồn kho. Giữ giấy/ribbon là lựa chọn thiết kế (không có hệ thống chi phí riêng cho từng vật liệu).

Xưởng quà: trừ giá vốn sản phẩm lúc bắt đầu làm; thành phẩm nhập kho khi thời gian chế tác hoàn thành.

## Ví dụ minh họa (không phải kết quả playtest)
Giả sử bán 5 chậu mẫu đơn tại giá 75 xu:
- Doanh thu: 5 × 75 = 375 xu.
- Giá vốn: 5 × 42 = 210 xu.
- Số dư đảm phí trước cố định: 165 xu.
- Nếu chỉ có các giao dịch này và không marketing: lợi nhuận ngày = 165 − 35 = 130 xu.
Đây chính là loại tư duy được giới thiệu trong Business Case 01; câu trả lời đúng thưởng 50 xu một lần.

## Hướng Business Analytics đề xuất
| Câu hỏi nghiên cứu | Dữ liệu cần thu | Phương pháp tương lai |
|---|---|---|
| Giá ảnh hưởng tỷ lệ mua thế nào? | giá, sản phẩm, visit, accepted, stock | bảng tỷ lệ, logistic regression mô phỏng |
| Marketing có tăng số lượt khách/lợi nhuận? | campaign, visits, revenue, costs | kịch bản controlled simulation, so sánh kết quả |
| Cần nhập bao nhiêu hàng để hạn chế hết kho? | sales, stock, stockout, lost demand | demand simulation, inventory rules |
| Có thể dự báo kết quả ngày? | lịch sử ngày, số lượt, sản phẩm và biến giải thích | baseline, rolling validation, forecast error |

Các dòng trên là **định hướng phát triển**, không có model ML/forecasting, KPI dashboard liên ngày hoặc thí nghiệm thực nghiệm đã được triển khai trong snapshot. Muốn đánh giá nghiêm túc cần logging, export, cỡ mẫu, kiểm soát yếu tố nhiễu và lặp seed; dữ liệu giả lập không đại diện khách thật.
