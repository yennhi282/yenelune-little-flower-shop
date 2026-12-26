# Development Process — Quy trình làm game
[← README](../README.md) · [Game Design](GAME_DESIGN.md)

![Development workflow](../diagrams/development-workflow.png)

## Cách dự án được tổ chức
Tài liệu này diễn giải quy trình làm sản phẩm phù hợp với source hiện tại và các tài nguyên đang có, không giả định có sprint, user test, milestone hay công cụ không được xác nhận.

| Giai đoạn | Công việc | Minh chứng trong repository |
|---|---|---|
| 1. Ý tưởng | Tiệm hoa cozy, bản sắc thiên nhiên/trăng, học kinh doanh | README và [portfolio](../YENELUNE-Portfolio.md) |
| 2. Thiết kế | Cửa hàng, nhân vật, vật phẩm, mùa, thú cưng, xưởng | [32 file PNG](ASSET_CATALOG.md), [GDD](GAME_DESIGN.md) |
| 3. Prototype | Xây scene, HUD, toolbar, modal, các thao tác | [index.html](../index.html) |
| 4. Logic | Khách, định giá, kho, thời gian, chế tác, local save | [Kiến trúc](TECHNICAL_ARCHITECTURE.md), [mô hình](BUSINESS_SIMULATION.md) |
| 5. Playtest | Kiểm tra tương tác, dữ liệu, đường dẫn ảnh; ghi lỗi | [Checklist](TESTING.md) |
| 6. Release | Giữ root tĩnh; kiểm tra Git status và triển khai | README, [changelog](../CHANGELOG.md) |
| 7. Improve | Thu phản hồi, ưu tiên tính năng và tối ưu hóa | [roadmap](../ROADMAP.md) |

## Nguồn asset và nguyên tắc
Nguồn archive chứa các ảnh minh họa đã được xây dựng cùng ChatGPT theo credits ban đầu. Không chỉnh/sinh lại logo thương hiệu. Các hình được gọi trực tiếp từ source được giữ tên và kích thước gốc; các bản thiết kế khác được bảo lưu như tài nguyên tham khảo. Nếu thay asset, kiểm tra tỉ lệ sprite, tọa độ crop, đường dẫn và CSS.
 
## Quy trình cập nhật đề xuất
```bash
git status
git switch -c feature/short-name
python3 -m http.server 8000
# Kiểm thử ở localhost, xem diff trước khi commit.
git add <file-da-kiem-tra>
git diff --cached --stat
git commit -m "Describe the change"
```

Merge vào main sau khi xem lại diff. Nếu Vercel đã kết nối repo, push main có thể kích hoạt deploy tự động. Kiểm tra domain production sau deploy, giữ console không lỗi và thực hiện smoke test. Không commit .env, .vercel hoặc file chứa credential.

## Quản lý công việc
- Mỗi thay đổi nên có mô tả thay đổi, tiêu chí chấp nhận, tệp ảnh liên quan và kiểm thử đơn giản.
- Phân biệt bug, improvement, feature và proposal.
- Ghi rõ dữ liệu giả lập trong tài liệu/ảnh demo.
- Cập nhật roadmap/changelog khi có mốc thực, không tuyên bố hoàn thành dựa trên thiết kế.
