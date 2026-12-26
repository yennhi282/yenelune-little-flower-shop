# Technical Architecture — Kiến trúc hệ thống
[← README](../README.md) · [Game Design](GAME_DESIGN.md)

![Architecture](../diagrams/architecture.png)

## Tổng quan / Overview
Ứng dụng web tĩnh, một trang. Source được kiểm tra: `ffb27b3f1284a69d631fd5cf1dab3b3ced1b8bbd`. File [index.html](../index.html) có 161.612 byte, 1.015 dòng, gồm HTML, CSS và JavaScript nội tuyến; 32 PNG cùng cấp, không có package.json hay bước build.

| Lớp | Công nghệ và trách nhiệm |
|---|---|
| Giao diện | HTML DOM, nút, modal, toolbar, event delegation |
| Trình bày | CSS responsive, custom properties, lớp sprite, animation |
| Rendering | Canvas 2D: xử lý cửa sổ/cảnh shop, bó hoa, hiệu ứng hạt mưa/tuyết |
| Simulation | Vanilla JS: customer queue, settlement, schedule, inventory, pricing |
| Persistence | localStorage theo origin; JSON, có xử lý lỗi đọc/ghi |
| Hosting | Static files; Vercel, có thể dùng GitHub Pages |

Không có server-side API, SDK backend, đăng nhập, payment gateway hoặc thư viện runtime từ CDN trong snapshot này.

## Bản đồ mã nguồn thực tế
Các mốc dòng tương ứng snapshot hiện tại; sẽ thay đổi nếu source được chỉnh sửa.

| Dòng | Module logic | Hàm / cấu trúc chính |
|---|---|---|
| 5–283 | CSS và cảnh | CSS variables, sprite sheets, season/weather rules |
| 285–289 | HTML UI | Header stats, scene, toolbar, overlay |
| 291–311 | Kinh doanh cơ bản | `defaults`, `save`, `sync`, `products`, `stock`, `marketing`, `ledger`, `challenge` |
| 312–340 | Moon Garden | `gardenState`, `gardenTick`, `gardenPanel` |
| 341–426 | Ngôn ngữ, thời gian | `viMap`, `localeRender`, `currentPhase`, `timeUpdate` |
| 427–574 | Phiên khách hàng và điều hướng | `chooseCustomerQueue`, `saleDecision`, `runCustomer`, `drainStaff`, `settleCustomer`, `finishLiveDay`, `walkRoute` |
| 575–657 | Lịch và chuẩn bị | `routineTick`, `prepareMorning`, `schedulePanel` |
| 658–735 | Thú cưng | `petWalk`, `petAction`, `choosePetAction` |
| 736–805 | Xưởng hoa, tên, kệ | `floristPanel`, `drawBouquet`, `displayRender`, `rackPanel` |
| 806–844 | Xưởng quà | `startGift`, `finishGift`, `giftTick` |
| 845–892 | Setup | `setupPanel`, `validShopHours` |
| 893–929 | Xử lý cảnh | `createShopScenery` |
| 930–1014 | Khí hậu và hiệu ứng | `activeClimate`, `climateRender`, `climatePanel`, `animateClimate` |

Các module là phạm vi logic trong **cùng một file**, không phải các file hoặc lớp độc lập. Một số hàm được mở rộng bằng wrapper trong các đoạn sau; vì thế phần logic cuối cùng được sử dụng không nhất thiết là định nghĩa đầu tiên.

## Customer lifecycle
![Customer lifecycle](../diagrams/customer-flow.png)

`createLiveSession()` tạo token phiên và danh sách customer records. `pump()` tối đa 3 khách đồng thời; mỗi actor có token, stage và trạng thái giữ hàng. `runCustomer` dùng waypoint và thời gian chờ. `staffJobs` tuần tự điều phối tư vấn và checkout. `settleCustomer` kiểm tra `q.done` để tránh tính giao dịch hai lần; cộng doanh thu và giảm stock khi mua. Khi kết thúc, `finishLiveDay` trừ overhead, cập nhật lịch sử và ngày mới.

Chủ tiệm dùng lưới điểm đi bộ hợp lệ, tìm đường BFS theo 4 hướng và nén đoạn thẳng; khách dùng các waypoint; độ sâu sprite cập nhật từ tọa độ chân. Không sử dụng engine game bên ngoài.

## Data model & storage
| Key | Dữ liệu |
|---|---|
| `lunar-demo-v1` | day, coins, happy, products, boost, caseDone, last, history, live, giftCrafts |
| `lunar-preferences-v1` | lang, mode, phase |
| `lunar-routine-v1` | enabled, giờ mở/đóng, clock, minute, paused, cycle, doneKey |
| `lunar-shop-profile-v1` | completed, tên chủ tiệm |
| `lunar-shop-name-v1` | Tên tiệm |
| `lunar-garden-v1` | Phiên focus, hạt, thời lượng, bộ sưu tập |
| `lunar-florist-v1` | Chậu, cành, công thức, giấy/ribbon, bó trưng bày |
| `lunar-climate-v1` | season, weather (auto hoặc tùy chọn) |

### Tuần tự cập nhật
1. Người chơi bấm điều khiển hoặc timer/animation kích hoạt logic.
2. Logic cập nhật object trạng thái và lưu dữ liệu.
3. `sync()` và các wrapper cập nhật số liệu, HUD, cảnh/ngôn ngữ.
4. Khi tải lại trang, đọc dữ liệu cùng origin (nếu hợp lệ), dựng lại giao diện và khôi phục phiên.

## Tài nguyên ảnh
Giữ mọi PNG ở repository root. Các CSS URL, src HTML và `new Image()` tham chiếu tương đối. File `florist-front-rack.png` (1670×942) có xử lý canvas theo kích thước được kiểm tra trong source. Việc di chuyển hoặc thay kích thước hình cần kiểm tra lại đường dẫn và logic tọa độ. Xem [danh mục ảnh](ASSET_CATALOG.md).

## Trade-offs và cải tiến kỹ thuật
Ưu: triển khai đơn giản, không phụ thuộc backend, dễ chạy thử. Hạn chế: file đơn lớn, nhiều timer và wrapper, khả năng test riêng từng hệ thống còn hạn chế; localStorage không bảo đảm đồng bộ thiết bị, có thể bị xóa; chưa có audit bảo mật toàn diện. Tách model/rendering/controller, test hàm kinh doanh, schema/versioning và export tiến độ là đề xuất tương lai, không phải thay đổi trong bản tài liệu này.
