# UML — YENELUNE Little Flower Shop

[← Project documentation](../../README.md) · [Game Design Document](../../docs/GAME_DESIGN.md) · [Technical Architecture](../../docs/TECHNICAL_ARCHITECTURE.md)

**Unified Modeling Language (UML)** là phương pháp trực quan hóa yêu cầu, thiết kế và hành vi của hệ thống. Bộ tài liệu này bổ sung 5 góc nhìn thiết kế cho prototype game; dựa trên source `index.html` snapshot `ffb27b3`, không thay đổi logic hoặc kiến trúc ứng dụng.

| Sơ đồ | Mục đích |
|---|---|
| [Use Case Diagram](#1-use-case-diagram) | Người dùng tương tác với chức năng gì? |
| [Conceptual Class Diagram](#2-conceptual-class-diagram) | Các đối tượng dữ liệu kinh doanh liên hệ thế nào? |
| [Activity Diagram](#3-activity-diagram) | Một ngày bán hàng diễn ra theo quy trình nào? |
| [State Machine Diagram](#4-state-machine-diagram) | Điều kiện chuyển trạng thái của tiệm là gì? |
| [Sequence Diagram](#5-sequence-diagram) | Các thành phần xử lý một giao dịch theo thứ tự nào? |

## 1. Use Case Diagram

![UML use case diagram](01-use-case.png)

**Actor chính:** người chơi. Các khách hàng, thú cưng và chủ tiệm được điều khiển trong game là đối tượng nội bộ, không phải người dùng hay hệ thống bên ngoài.

Các chức năng hiện diện: setup, điều chỉnh giá/kho, marketing, vận hành tiệm, xưởng hoa, xưởng quà, sổ kinh doanh, Moon Garden, thời gian/khí hậu, business case.

**Source:** [Graphviz DOT](01-use-case.dot).

## 2. Conceptual Class Diagram

![UML conceptual class diagram](02-domain-class.png)

Biểu đồ biểu diễn mô hình kinh doanh cốt lõi trong JavaScript:

- `GameState`: object trạng thái chung, sản phẩm, phiên đang chạy và lịch sử.
- `Product`: một trong 5 nhóm hàng ở trạng thái mặc định.
- `LiveSession`: một phiên bán hàng nếu tiệm đang hoạt động.
- `CustomerRecord`: một bản ghi khách trong hàng chờ, với lựa chọn sản phẩm theo index.
- `SalesRow`: tổng hợp số lượng và doanh thu theo sản phẩm.
- `DailyLedger`: snapshot kết quả sau khi đóng ngày.

**Lưu ý:** Đây là mô hình lớp **khái niệm**, tên các đối tượng để mô tả cấu trúc dữ liệu, không tuyên bố tồn tại các khai báo `class` tương ứng. Source thực tế sử dụng objects, arrays và functions. Các liên kết 5 hàng tương ứng dữ liệu mặc định hiện tại; lịch sử từ save cũ có thể khác. Trạng thái profile, routine, flora, garden, climate và preferences được lưu bằng các key riêng; xem [Technical Architecture](../../docs/TECHNICAL_ARCHITECTURE.md).

**Source:** [Graphviz DOT](02-domain-class.dot).

```mermaid
classDiagram
  class GameState {
    day
    coins
    happy
    boost
    caseDone
    history
    live
    last
  }
  class Product {
    name
    cost
    price
    stock
    ideal
  }
  class LiveSession {
    token
    day
    closing
    revenue
    cogs
    marketingCost
    happyTotal
  }
  class CustomerRecord {
    id
    type
    roll
    helpWanted
    done
    purchased
  }
  class DailyLedger {
    day
    revenue
    cogs
    fixed
    marketingCost
    profit
    visits
    sold
  }
  class SalesRow {
    name
    icon
    qty
    revenue
  }

  GameState "1" *-- "5" Product : products
  GameState "1" *-- "0..1" LiveSession : live
  GameState "1" *-- "0..*" DailyLedger : history
  LiveSession "1" *-- "0..*" CustomerRecord : queue
  LiveSession "1" *-- "5" SalesRow : rows
  DailyLedger "1" -- "5" SalesRow : rows
  CustomerRecord ..> Product : type index
  LiveSession ..> DailyLedger : end day
```

## 3. Activity Diagram

![UML activity diagram](03-activity.png)

Biểu diễn luồng vận hành theo lịch, trong trường hợp người chơi có hàng và chuẩn bị mở tiệm. Khách có thể không mua; khi đóng cửa, tiếp tục xử lý khách đã vào trước khi ghi ledger. Đây là luồng tóm tắt: phiên thủ công có thể kết thúc sau khi hết khách và phiên theo lịch có thể chờ thêm wave khách khi còn thời gian.

**Source:** [Graphviz DOT](03-activity.dot).

```mermaid
flowchart TD
    A((Start)) --> B["Chuẩn bị, chỉnh giá, nhập kho"]
    B --> C{"Đến giờ, chuẩn bị xong, có hàng?"}
    C -->|Không| B
    C -->|Có| D["Mở phiên bán hàng"]
    D --> E["Khách vào và xem hàng; tư vấn nếu cần"]
    E --> F{"Khách mua và còn hàng?"}
    F -->|Có| G["Giữ hàng, gói, thanh toán, cập nhật dữ liệu"]
    F -->|Không| H["Ghi kết quả không mua"]
    G --> I{"Đến giờ đóng / kết thúc sớm?"}
    H --> I
    I -->|Không| E
    I -->|Có| J["Không nhận khách mới; xử lý khách trong tiệm"]
    J --> K["Tổng kết ledger; lưu; ngày + 1"]
    K --> L((End))
```

## 4. State Machine Diagram

![UML state machine diagram](04-state-machine.png)

Các trạng thái khái niệm được ánh xạ sang `routineTick()`, `routineHud()`, `startLiveDay()`, `closeScheduled()`, `maybeFinish()` và `finishLiveDay()`.

- CLOSED là tiệm chưa có phiên bán hàng và không ở giai đoạn chuẩn bị.
- PREPARING phản ánh quá trình chuẩn bị và đợi đến giờ mở.
- OPEN là `state.live` tồn tại và chưa `closing`.
- CLOSING là `state.live.closing`; không nhận thêm khách.
- DAY COMPLETED là bước tổng kết; không phải nhãn trạng thái lâu dài lưu riêng.

Các trạng thái trên mô tả mô hình vận hành; không phải enum chính thức của code. CLOSING có thể hiển thị nhãn giao diện khác ở bảng tên tiệm.

**Source:** [Graphviz DOT](04-state-machine.dot).

```mermaid
stateDiagram-v2
    [*] --> CLOSED: setup
    CLOSED --> PREPARING: thời gian chuẩn bị
    PREPARING --> OPEN: đủ điều kiện mở
    PREPARING --> CLOSED: ngoài lịch chuẩn bị
    CLOSED --> OPEN: mở thủ công nếu lịch tắt và có hàng
    OPEN --> CLOSING: đến giờ đóng hoặc xác nhận kết thúc sớm
    OPEN --> DAY_COMPLETED: phiên thủ công hết khách
    CLOSING --> DAY_COMPLETED: hết khách cần xử lý
    DAY_COMPLETED --> CLOSED: lưu và tăng ngày
```

## 5. Sequence Diagram

![UML sequence diagram](05-sequence.png)

Một giao dịch mua thành công: `runCustomer()` điều phối nhân vật khách; hàng chờ staff quy định thứ tự tư vấn và checkout; `settleCustomer()` kiểm tra `q.done`, cập nhật tồn kho, xu và chỉ tiêu phiên. `sync()` cập nhật HUD và lưu state. Các thông điệp thể hiện luồng logic, không phải mọi lời gọi JS trực tiếp; nhánh khách từ chối có trong activity diagram.

```mermaid
sequenceDiagram
    participant C as Khách mô phỏng
    participant R as runCustomer()
    participant Q as Staff queue / drainStaff()
    participant S as settleCustomer()
    participant D as Game state / save()
    C->>R: Vào tiệm, xem hàng
    opt Cần tư vấn
        R->>Q: requestStaff(help)
        Q-->>R: Hoàn tất hỗ trợ
    end
    Note over R: Kiểm tra giá, roll, stock khả dụng
    alt Khách mua
        Note over R: Giữ chỗ và ghi giá, giá vốn
        R->>Q: requestStaff(checkout)
        Q->>S: Gói, thanh toán, settle
        S->>D: stock - 1, coins, revenue, COGS, happiness
        S-->>Q: Kết quả giao dịch
        Q-->>R: Job hoàn tất
    else Khách không mua
        R->>S: settle không mua
        S->>D: Ghi kết quả và happiness
    end
    R-->>C: Rời tiệm
```

## Tạo lại hình

File nguồn sửa được: DOT (4 sơ đồ) và Mermaid trong tài liệu. [render_uml.py](render_uml.py) cũng tái tạo toàn bộ PNG với Graphviz, Python, Matplotlib và Pillow (chỉ cần khi muốn vẽ lại, **không phải dependency của game**).

```bash
cd diagrams/uml
python3 render_uml.py
```

Không thêm backend, không thay đổi game, không khẳng định đã chuyển code sang OOP. Các biểu đồ là tài liệu thiết kế từ mã nguồn hiện tại.
