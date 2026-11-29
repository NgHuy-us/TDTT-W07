# Báo cáo dự án: Quản lý phiên bản với Git & GitHub
## 1. Project Overview
 
**Dự án:** SÁCH CỦA BẠN – website bán sách cũ, sách hiếm, sách có chữ ký (HTML, CSS, JavaScript thuần, 7 trang).
 
- Repository: https://github.com/NgHuy-us/TDTT-W07
- GitHub Pages: https://nghuy-us.github.io/TDTT-W07/index.html
- Tag: https://github.com/NgHuy-us/TDTT-W07/releases/tag/v1.0.0
 
## 2. Team Contributions
 
| Thành viên | Task phụ trách | Đóng góp | Bằng chứng |
|---|---|---|---|
| Đỗ Cao Gia Huy |Task 1, Task 2, Task 3, Task 4, Task 5| Viết chức năng đăng bài của người bán, tạo và review PR, tham gia tạo và sửa conflict, tham gia revert commmit| [Commmit](https://github.com/NgHuy-us/TDTT-W07/commits/main/?author=docaohuy2k7-source) [Link PR](https://github.com/NgHuy-us/TDTT-W07/pulls?q=is%3Apr+state%3Aclosed+author%3Adocaohuy2k7-source)
| Ngũ Hoàng Cường |Task 1, Task 2, Task 3| Viết chức năng trò chuyện giữa người mua và người bán, Tạo PR | [Commmit](https://github.com/NgHuy-us/TDTT-W07/commits/feature/chat-page)  [Link PR](https://github.com/NgHuy-us/TDTT-W07/pulls?q=is%3Apr+state%3Aclosed+author%3Ahoangcuong22112007-oss)
| Nguyễn Gia Huy |Task 1, Task 2, Task 3, Task 4, Task 5, Task 6|Viết chức năng tìm kiếm sách, tạo và review PR, tham gia tạo và sửa conflict, tham gia revert commmit, viết trang web con, ghép nối và deploy website| [Commit](https://github.com/NgHuy-us/TDTT-W07/commits/main?author=NgHuy-us) [Link PR](https://github.com/NgHuy-us/TDTT-W07/pulls?q=is%3Apr+state%3Aclosed+author%3ANgHuy-us)
| Võ Văn Vọng |Task 1, Task 2, Task 3|Thiết kế, viết trang chủ, tạo PR|[Commit](https://github.com/NgHuy-us/TDTT-W07/commits/main?author=vovong951-web) [Link PR](https://github.com/NgHuy-us/TDTT-W07/pulls?q=is%3Apr+state%3Aclosed+author%3Avovong951-web)
| Nguyễn Minh Trí |Task 1, Task 2, Task 3|Viết tính năng đề cử và đánh giá sách, tạo và review PR|[Commit](https://github.com/NgHuy-us/TDTT-W07/commits/main?author=ngmtri-dev) [Link PR](https://github.com/NgHuy-us/TDTT-W07/pulls?q=is%3Apr+state%3Aclosed+author%3Angmtri-dev)
| Võ Trần Thái Sơn |Task 1, Task 2, Task 3|Viết tính năng thanh toán, giỏ hàng, lựa chọn sách, tạo PR|[Commit](https://github.com/NgHuy-us/TDTT-W07/commits/feature/customer) [Link PR](https://github.com/NgHuy-us/TDTT-W07/pulls?q=is%3Apr+state%3Aclosed+author%3AVTTS1210)
 
## 3. Implementation and Evidence
 
### Task 1. Repository và commit
 
- **Work completed:** Tạo repository, cấu hình Git, thêm `README.md`, `.gitignore`, `CHANGELOG.md` và các trang HTML. Mỗi thành viên có ít nhất 3 commit.
- **Evidence:**
  - Link danh sách commmit: https://github.com/NgHuy-us/TDTT-W07/commits
  - Quá trình commit bằng lệnh của một số thành viên: [images/Task_1/](images/Task_1/)
- **Result:** Mỗi thành viên có đủ commit với message rõ ràng.
### Task 2. Nhánh (Branches)
 
- **Work completed:** Mỗi thành viên clone repo và làm việc trên nhánh riêng, ví dụ `feature/book-search`, `feature/update-title-a`, `feature/update-title-b`, `fix/navigation-links`, `feature/more-pages`. Nhóm có ít nhất 5 nhánh feature.
- **Evidence:** 
    - Danh sách nhánh: https://github.com/NgHuy-us/TDTT-W07/branches
- **Result:** Tất cả tính năng được phát triển trên nhánh riêng, không commit thẳng vào `main`.
### Task 3. Pull Request
 
- **Work completed:** Mỗi tính năng được gộp vào `main` qua Pull Request. Khi merge chọn **Create a merge commit** để giữ đủ commit của từng người và thấy rõ nhánh trong lịch sử.
- **Evidence:**
  - link danh sách PR: https://github.com/NgHuy-us/TDTT-W07/pulls?q=is%3Apr+state%3Aclosed
  - link ảnh quá trình review: [images/Task_3/](images/Task_3/)
- **Result:**  PR đã merge, trong đó PR có review. Mọi thành viên đều tạo hoặc review PR.
### Task 4. Giải quyết merge conflict
 
- **Work completed:** <Nguyễn Gia Huy> tạo nhánh `feature/update-title-a` và <Đỗ Cao Gia Huy> tạo nhánh `feature/update-title-b`, cùng tách từ `main`. Hai người sửa **cùng một dòng** heading trong `index.html` (`<h3>Danh mục nổi bật</h3>`), mỗi người một nội dung khác nhau. Nhánh A được merge trước; khi merge nhánh B, Git báo conflict. Nhóm mở `index.html`, chọn nội dung cuối cùng, xóa các dấu `<<<<<<<`, `=======`, `>>>>>>>`, rồi commit.
- **Evidence:**
  - Tạo commit đầu: [images/Task_4/Nguyen_Gia_Huy/](images/Task_4/Nguyen_Gia_Huy/)
  - Tạo conflict và sửa conflict: [images/Task_4/Do_Cao_Gia_Huy/](images/Task_4/Do_Cao_Gia_Huy/)
- **Result:** Conflict được giải quyết, `main` có heading cuối cùng là "<Sách nổi bật>".
### Task 5. Revert commit
 
- **Work completed:** <Nguyễn Gia Huy> cố ý commit một liên kết điều hướng sai trong `index.html`. <Đỗ Cao Gia Huy> tìm commit lỗi bằng `git log`, dùng `git revert <mã commit>` để hoàn tác, và kiểm tra website hoạt động lại bình thường.
- **Evidence:**
  - Commit lỗi và revert: [images/Task_5/Do_Cao_Gia_Huy/](images/Task_5/Do_Cao_Gia_Huy/)
- **Result:** Lịch sử Git giữ nguyên cả commit lỗi và commit revert; liên kết hoạt động đúng.
### Task 6. Release và deploy
 
- **Work completed:** Cập nhật `README.md` và `CHANGELOG.md`, sửa liên kết điều hướng giữa 7 trang, tạo tag `v1.0.0`, bật GitHub Pages (Settings → Pages, nhánh `main`, thư mục root).
- **Evidence:**
  - Tag: https://github.com/NgHuy-us/TDTT-W07/releases/tag/v1.0.0
  - Website: https://nghuy-us.github.io/TDTT-W07/index.html
- **Result:** Website chạy công khai, các trang liên kết với nhau.
