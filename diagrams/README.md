# Diagrams — Sơ đồ dự án
[← README](../README.md)

Sơ đồ được tạo dựa trên mã nguồn và phạm vi thiết kế; file PNG hiển thị sẵn trong GitHub. File DOT là nguồn có thể chỉnh sửa bằng Graphviz. Mermaid dưới đây là dạng sơ đồ gọn, có thể render trực tiếp trên GitHub.

## 1. Technical architecture

![Technical architecture](architecture.png)

[DOT source](architecture.dot)

```mermaid
flowchart TD
  P["Người chơi"] --> UI["HTML DOM + CSS"]
  UI -->|Events| JS["Vanilla JavaScript + game state"]
  JS --> B["Business simulation"]
  JS --> C["Flower & Gift Studio / Moon Garden"]
  JS --> E["Schedule / weather / pets"]
  JS -->|Cập nhật| UI
  B --> S["localStorage"]
  C --> S
  E --> R["CSS sprites + Canvas 2D"]
  A["PNG assets gốc"] --> R
  H["Static hosting: Vercel"] --> UI
  H --> A
```

## 2. Gameplay loop

![Gameplay](gameplay-loop.png)

[DOT source](gameplay-loop.dot)

```mermaid
flowchart TD
  A["Thiết lập lần đầu"] --> B["Đóng cửa: nhập hàng, giá, xưởng"]
  B --> C["Chuẩn bị trước giờ mở"]
  C -->|Đến giờ, có hàng| D["Mở cửa, khách vào"]
  D -->|Mua| E["Tư vấn, gói, thanh toán"]
  E -->|Còn thời gian| D
  D -->|Đến giờ đóng hoặc kết thúc sớm| F["Chốt khách đang trong tiệm"]
  E -->|Closing| F
  F --> G["Ledger: kết quả ngày"]
  G --> H["Đánh giá và điều chỉnh"]
  H --> B
```

## 3. Customer lifecycle

![Customer flow](customer-flow.png)

[DOT source](customer-flow.dot)

```mermaid
flowchart TD
  A["Customer queue"] --> B["Vào tiệm / xem hàng"]
  B -->|Cần hỗ trợ| C["Tư vấn qua staff queue"]
  B -->|Không cần hỗ trợ| D{"Quyết định mua?"}
  C --> D
  D -->|Còn hàng, đồng ý giá| E["Giữ phần hàng và ghi giá"]
  D -->|Từ chối| F["Không mua"]
  E --> G["Gói, đóng túi, checkout"]
  G --> H["Settle once: stock, coins, revenue, COGS"]
  H --> I["Rời tiệm + happiness"]
  F --> I
```

## 4. Development workflow

![Development workflow](development-workflow.png)

[DOT source](development-workflow.dot)

```mermaid
flowchart LR
  A["Ý tưởng"] --> B["Game & asset design"] --> C["Prototype"]
  C --> D["Business simulation"] --> E["Playtest"]
  E -->|Khi đạt| F["GitHub / Vercel"] --> G["Cải tiến"]
  G --> B
```

Đây là quy trình phát triển đề xuất dựa trên sản phẩm hiện tại, không phải bản ghi xác nhận từng bước đã thực hiện.

## Regenerate PNG
Nếu đã cài Graphviz:

```bash
dot -Tpng architecture.dot -o architecture.png
dot -Tpng gameplay-loop.dot -o gameplay-loop.png
dot -Tpng customer-flow.dot -o customer-flow.png
dot -Tpng development-workflow.dot -o development-workflow.png
```
