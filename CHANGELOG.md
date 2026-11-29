# Changelog

## [1.0.0] - 2026-11-29
### Added
- Trang Sách (`books.html`): tìm kiếm, lọc thể loại/giá, sắp xếp, xem chi tiết.
- Giỏ hàng và thanh toán (`cart.html`), lưu bằng localStorage.
- Trang Đăng bán (`sell.html`) với kiểm tra thông tin sách và gian hàng.
- Trang Giới thiệu & Liên hệ (`about.html`).
- `js/data.js`: dữ liệu và hàm dùng chung (tìm kiếm, giỏ hàng).
- Chức năng tìm kiếm sách (`js/search.js`, `search_books.py`).
- Đề cử & đánh giá (`recommend.html`), tin nhắn (`chat.html`).
- `run.py` để chạy module Người bán (Flask).
- README.md và CHANGELOG.md.

### Changed
- Tin nhắn được lưu lại khi tải lại trang.
- Biểu tượng giỏ hàng hiển thị số sách thật.
- Thanh tìm kiếm ở mọi trang chuyển sang trang Sách.

### Fixed
- Sửa các liên kết điều hướng bị chết (`#`, `books.html`, `sell.html`, `about.html`).
- Đồng bộ menu giữa các trang.
