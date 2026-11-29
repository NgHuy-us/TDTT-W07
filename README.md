# SÁCH CỦA BẠN – Website bán sách cũ

Website bán sách cũ, sách hiếm, sách có chữ ký. Bài tập nhóm môn Git & GitHub (W07).

## Team Members
| Thành viên | Phần phụ trách |
|---|---|
| Đỗ Cao Gia Huy | Người bán: đăng sách |
| Ngũ Hoàng Cường | Trò chuyện giữa người mua và người bán |
| Nguyễn Gia Huy | Tìm kiếm sách |
| Võ Văn Vọng | Trang chủ, giao diện web |
| Nguyễn Minh Trí | Đề củ, đánh giá |
| Võ Trần Thái Sơn | Người mua: Lựa chọn sách, Thanh toán, Giỏ hàng |

## Features
- **Trang chủ** (`index.html`): banner, danh mục, sách nổi bật, sách bán chạy, tìm kiếm ngay trên trang.
- **Sách** (`books.html`): tìm theo tên/tác giả (không phân biệt dấu), lọc thể loại và giá, sắp xếp, xem chi tiết, thêm vào giỏ.
- **Giỏ hàng & thanh toán** (`cart.html`): đổi số lượng, tính phí giao hàng (miễn phí từ 500.000 đ), kiểm tra thông tin, đặt hàng.
- **Đăng bán** (`sell.html`): đăng sách, kiểm tra hợp lệ (tên, giá 1.000–10.000.000, ≥ 1 thẻ), gian hàng, đưa lên/gỡ khỏi chợ.
- **Đề cử & Đánh giá** (`recommend.html`): chấm sao và nhận xét.
- **Tin nhắn** (`chat.html`): trò chuyện giữa người mua và người bán (giả lập).
- **Giới thiệu & Liên hệ** (`about.html`): giới thiệu, tin về sách, form liên hệ.

Dữ liệu (giỏ hàng, sách đăng bán, đánh giá, tin nhắn, đơn hàng) được lưu trong `localStorage` của trình duyệt, không cần server.

## Technologies
HTML, CSS, JavaScript thuần (không framework), Git & GitHub, GitHub Pages.
Ngoài ra repo có bản Python/Flask (`app.py`, `buyer.py`, `bookstore/`, `search_books.py`) để chạy thử trên máy, không dùng cho GitHub Pages.

## Run
Website tĩnh: mở `index.html` bằng trình duyệt, hoặc `python -m http.server` rồi vào http://localhost:8000.

Bản Flask (tùy chọn):
```bash
pip install -r bookstore/requirements.txt
python app.py      # trang chủ + mua sách: http://127.0.0.1:5000/sach
python run.py      # module người bán:     http://127.0.0.1:5000/sell/
python -m pytest   # chạy test
python search_books.py "nha gia kim"   # tìm sách bằng dòng lệnh
```

## Structure
| Đường dẫn | Vai trò |
|---|---|
| `*.html` | 7 trang của website |
| `js/data.js` | Dữ liệu sách, tìm kiếm, giỏ hàng dùng chung |
| `js/search.js`, `books.js`, `cart.js`, `sell.js`, `about.js`, `recommend.js`, `chat.js` | Mã riêng từng trang |
| `css/` | Giao diện |
| `bookstore/`, `app.py`, `buyer.py` | Bản Flask (đăng nhập, kiểm tra ảnh, giỏ hàng phía server) |
| `tests/` | Test cho module người bán |

## Links
- GitHub Pages: https://nghuy-us.github.io/TDTT-W07/index.html
- Báo cáo: [docs/REPORT.md](docs/REPORT.md)
- Nhật ký thay đổi: [CHANGELOG.md](CHANGELOG.md)
