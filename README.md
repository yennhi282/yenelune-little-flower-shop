# YENELUNE — Little Flower Shop

A cozy bilingual flower-shop management & business-learning game.

*Small beginnings. Lasting value.*

[Chơi game / Play the game](https://yenelune-little-flower-shop.vercel.app/) · [YENELUNE](https://yenelune.vercel.app/) · [Repository](https://github.com/yennhi282/yenelune-little-flower-shop)

![Thiết kế cửa hàng hoa trong source / Original shop scene asset](florist-front-rack.png)

*Hình thiết kế gốc của cửa hàng được sử dụng trong game (không phải ảnh chụp màn hình gameplay).*

## Giới thiệu / Overview

**Little Flower Shop** là dự án sáng tạo độc lập của YENELUNE, kết hợp thiết kế truyền thông số, game management và mô phỏng các quyết định kinh doanh. Người chơi xây dựng một tiệm hoa nhỏ, lựa chọn giá bán, nhập hàng, trồng hoa, thiết kế bó hoa, phục vụ khách hàng và xem kết quả kinh doanh mỗi ngày. Không gian được lấy cảm hứng từ thiên nhiên, hoa lá và ánh trăng.

An independent, browser-based cozy simulation that combines creative technology, digital media and business education. Players can manage a flower shop, create handmade products and explore how pricing, inventory, marketing and customer service affect simulated business results.

| Thông tin | Chi tiết |
|---|---|
| Thể loại / Genre | Cozy game · Business simulation · Educational technology |
| Nền tảng / Platform | Web browser |
| Ngôn ngữ / Languages | Tiếng Việt · English |
| Công nghệ / Stack | HTML, CSS, vanilla JavaScript, Canvas 2D, localStorage |
| Triển khai / Hosting | Vercel (static website) |
| Trạng thái / Status | Playable prototype — Playtest 02 |
| Thiết kế / Creative direction | Yenii / YENELUNE |

## Tính năng hiện có / Implemented features

- **Cá nhân hóa:** đặt tên tiệm và chủ tiệm, chuyển Anh–Việt, cài giờ mở/đóng cửa trong cùng một ngày.
- **Không gian:** 8 giai đoạn ánh sáng, 4 mùa, 4 trạng thái thời tiết; cảnh quan và trang phục thú cưng thay đổi theo mùa.
- **Khách hàng:** tự đi vào tiệm, xem hàng, quyết định mua, cần tư vấn, chờ gói quà và thanh toán; người chơi có thể ưu tiên phục vụ.
- **Chủ tiệm và thú cưng:** di chuyển chủ tiệm bằng click, phím mũi tên hoặc WASD; mèo Mochi và chó Mây tự sinh hoạt.
- **Xưởng hoa:** gieo, tưới, thu hoạch 4 loại hoa, phối 3–8 cành, chọn giấy gói và ruy băng, làm bó hoa và bày bán.
- **Xưởng quà:** làm nến thơm và thiệp chúc mừng, tùy chọn mùi hương, màu sắc hoặc họa tiết.
- **Quản lý kinh doanh:** 5 sản phẩm, điều chỉnh giá và lợi nhuận đơn vị, nhập kho, chiến dịch Moon Mail, doanh thu, giá vốn, chi phí và mức hài lòng.
- **Học tập:** Business Case 01 về số dư đảm phí; Moon Garden dùng thời gian tập trung để nuôi cây.
- **Lưu tiến độ:** tiến độ trong trình duyệt, không cần tài khoản hoặc máy chủ riêng.

The current prototype includes all the features described above. The advanced analytics features in the roadmap are proposals, not a deployed forecasting system.

## Thư viện hình ảnh / Art gallery

| Cảnh quan mùa xuân / Spring | Cảnh quan mùa đông / Winter |
|:--:|:--:|
| ![Spring meadow with haitang](meadow-haitang.png) | ![Winter meadow](meadow-winter.png) |
| [Mùa hạ](meadow-summer.png) · [Mùa thu](meadow-autumn.png) | [Khung cảnh ánh trăng](lunar-meadow.png) |

| Xưởng quà / Gift workshop | Thú cưng theo mùa / Seasonal pets |
|:--:|:--:|
| ![Gift workshop illustration](gift-workshop.png) | ![Winter pet sprite sheet](pets-winter.png) |
| [Bộ sprite nhân vật](people-walk.png) | [Xuân](pets-spring.png) · [Hạ](pets-summer.png) · [Thu](pets-autumn.png) |

*Các ảnh trên là tài nguyên minh họa gốc có trong source, không phải screenshot gameplay.*

[Xem đầy đủ 32 tài nguyên hình ảnh](docs/ASSET_CATALOG.md) · [Hướng dẫn bổ sung ảnh gameplay thật](screenshots/README.md)

## Cơ chế hoạt động / Gameplay loop

![Gameplay loop](diagrams/gameplay-loop.png)

[Xem sơ đồ chi tiết và trạng thái đóng/mở tiệm](diagrams/README.md)

## Kiến trúc kỹ thuật / Technical architecture

![Technical architecture](diagrams/architecture.png)

Game là ứng dụng tĩnh chạy trên trình duyệt. Một file [index.html](index.html) chứa bố cục HTML, CSS và logic JavaScript; các ảnh PNG được phục vụ cùng cấp. Không có bước build, package manager, cơ sở dữ liệu máy chủ hoặc thanh toán tiền thật trong source này.

## Mô hình kinh doanh / Business learning

| Quyết định | Phản hồi mô phỏng |
|---|---|
| Giá bán | Xác suất mua, lãi đơn vị, mức hài lòng |
| Nhập hàng | Tồn kho tăng, xu giảm |
| Marketing | Chi phí 60 xu, số khách ban đầu dự kiến tăng 40% |
| Phục vụ | Tư vấn/gói hàng, mức hài lòng |
| Sản phẩm tự làm | Thành phẩm vào kho, chi phí nguyên liệu |
| Đóng cửa | Tổng hợp doanh thu, giá vốn, chi phí và lợi nhuận hoạt động |

Đây là mô hình học tập với số liệu và xu giả lập. Không sử dụng kết quả như dự báo doanh thu thật.

[Chi tiết công thức và ví dụ](docs/BUSINESS_SIMULATION.md)

## Quy trình phát triển / Development workflow

![Development workflow](diagrams/development-workflow.png)

Sơ đồ mô tả quy trình làm sản phẩm và duy trì dự án; không khẳng định mọi bước kiểm thử đã hoàn thành. Xem [tài liệu phát triển](docs/DEVELOPMENT_PROCESS.md).

## Tài liệu dự án / Documentation

| Tài liệu | Nội dung |
|---|---|
| [Game Design Document](docs/GAME_DESIGN.md) | Thiết kế trò chơi, vòng lặp, các hệ thống |
| [Technical Architecture](docs/TECHNICAL_ARCHITECTURE.md) | Mã nguồn, rendering, lưu tiến độ |
| [Development Process](docs/DEVELOPMENT_PROCESS.md) | Quy trình thiết kế, lập trình và triển khai |
| [Asset Catalog](docs/ASSET_CATALOG.md) | 32 ảnh minh họa, liên kết, kích thước |
| [Business Simulation](docs/BUSINESS_SIMULATION.md) | Cơ chế tính giá, lượng khách, doanh thu, chi phí |
| [Testing & limitations](docs/TESTING.md) | Kiểm tra đã thực hiện và checklist playtest |
| [Diagrams](diagrams/README.md) | Sơ đồ, file nguồn Graphviz |
| [Roadmap](ROADMAP.md) | Hướng phát triển tương lai |
| [Changelog](CHANGELOG.md) | Mốc phiên bản có bằng chứng |
| [Portfolio entry](YENELUNE-Portfolio.md) | Mô tả dự án song ngữ |

## Chạy thử trên máy / Run locally

Yêu cầu: trình duyệt hiện đại; Python 3 nếu dùng web server cục bộ.

```bash
git clone https://github.com/yennhi282/yenelune-little-flower-shop.git
cd yenelune-little-flower-shop
python3 -m http.server 8000
```

Mở [http://localhost:8000](http://localhost:8000). Chọn ngôn ngữ, nhập tên và giờ mở/đóng tiệm. Để trải nghiệm nhanh, vào cài đặt và chọn **Chạy thử từ 03:00** thay cho giờ thực.

Trên Vercel, giữ thư mục xuất bản tại repository root; không cần build. Không đổi vị trí `index.html` hoặc các file PNG gốc nếu chưa sửa đường dẫn trong mã nguồn. GitHub Pages cũng có thể phục vụ thư mục root nếu được bật.

## Cấu trúc repository

```text
yenelune-little-flower-shop/
├── index.html                 # HTML + CSS + JavaScript
├── *.png                      # 32 ảnh minh họa gốc
├── README.md
├── YENELUNE-Portfolio.md
├── ROADMAP.md
├── CHANGELOG.md
├── docs/                      # Thiết kế, kỹ thuật, mô hình, kiểm thử
├── diagrams/                  # PNG + DOT nguồn
├── screenshots/               # Hướng dẫn và nơi lưu screenshot thật
├── .gitignore
└── .nojekyll
```

## Lưu ý / Limitations

- Dữ liệu lưu bằng localStorage theo trình duyệt và domain; chuyển máy/domain không tự đồng bộ.
- Game không bán hàng khi trang đã đóng. Đây không phải cửa hàng thật hay hệ thống kế toán.
- Các quyết định của khách có thành phần ngẫu nhiên. Thời tiết chỉ ảnh hưởng hình ảnh và sinh hoạt thú cưng, chưa điều chỉnh doanh số.
- Đây là bản thử nghiệm đang phát triển; xem [kế hoạch](ROADMAP.md) và [checklist kiểm thử](docs/TESTING.md).

## Credits & usage

Concept and creative direction: **Yenii (Nguyễn Trần Yến Nhi) / YENELUNE**.

Implementation and original generated game illustrations were created collaboratively with ChatGPT, as stated in the source project credits.

Chưa cấp giấy phép tái sử dụng riêng cho dự án. Repository công khai không đồng nghĩa với cấp quyền sao chép, phân phối lại hoặc sử dụng thương mại. Liên hệ chủ dự án trước khi tái sử dụng.

© 2026 YENELUNE — Little Flower Shop.

*Small beginnings. Lasting value.*

## UML — Game System Design

[View all 5 UML diagrams](diagrams/uml/README.md)
