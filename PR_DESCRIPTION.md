## Title
[Người mua] Thêm trang mua sách: danh sách + bộ lọc, chi tiết, giỏ hàng, thanh toán

## Description
**Người làm:** Sơn (phần Người mua)

### Đã làm
- `/sach`: danh sách sách, tìm kiếm theo tên/tác giả, lọc theo thể loại, khoảng giá, sắp xếp giá
- `/sach/<id>`: trang chi tiết sách, nút "Thêm vào giỏ" và "Mua ngay" (sách chưa có giá hiển thị "Liên hệ", không cho mua)
- `/gio-hang`: xem giỏ, cập nhật số lượng, xóa sách, tính tiền hàng + phí giao (miễn phí từ 500.000 đ)
- `/thanh-toan`: form thông tin nhận hàng + chọn COD/chuyển khoản, kiểm tra dữ liệu nhập
- `/dat-hang-thanh-cong`: trang xác nhận đơn hàng

### Cách tổ chức code
- Toàn bộ code mới nằm trong `buyer.py` (Flask Blueprint) để hạn chế conflict với phần của các bạn khác.
- `app.py` chỉ sửa 3 chỗ: import + đăng ký blueprint + `secret_key` (cho session giỏ hàng); nút "Mua sách ngay" và icon "Giỏ hàng" ở trang chủ được gắn link.

### Lưu ý khi merge
- Dữ liệu sách đang là `CATALOG` mẫu trong `buyer.py`, cần nối với phần Người bán (đăng bài) sau.
- Chưa có tính năng: chat người mua - người bán, đăng nhập, đấu giá/đề cử.
- Có thể conflict ở `app.py` (dòng import/`secret_key` và 2 thẻ ở trang chủ) với phần giao diện.

### Cách chạy thử
```
pip install flask
python app.py
```
Mở http://127.0.0.1:5000/sach
