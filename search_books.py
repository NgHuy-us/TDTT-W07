import argparse
import unicodedata

# Dữ liệu mẫu (có thể thay bằng dữ liệu thật của nhóm)
BOOKS = [
    {"id": 1, "title": "Nhà Giả Kim", "author": "Paulo Coelho", "category": "Tiểu thuyết", "price": 79000},
    {"id": 2, "title": "Đắc Nhân Tâm", "author": "Dale Carnegie", "category": "Kỹ năng", "price": 86000},
    {"id": 3, "title": "Dế Mèn Phiêu Lưu Ký", "author": "Tô Hoài", "category": "Thiếu nhi", "price": 55000},
    {"id": 4, "title": "Tôi Thấy Hoa Vàng Trên Cỏ Xanh", "author": "Nguyễn Nhật Ánh", "category": "Tiểu thuyết", "price": 90000},
    {"id": 5, "title": "Sapiens: Lược Sử Loài Người", "author": "Yuval Noah Harari", "category": "Lịch sử", "price": 189000},
    {"id": 6, "title": "Atomic Habits", "author": "James Clear", "category": "Kỹ năng", "price": 129000},
    {"id": 7, "title": "Clean Code", "author": "Robert C. Martin", "category": "Công nghệ", "price": 350000},
    {"id": 8, "title": "Pro Git", "author": "Scott Chacon", "category": "Công nghệ", "price": 210000},
    {"id": 9, "title": "Hoàng Tử Bé", "author": "Antoine de Saint-Exupéry", "category": "Thiếu nhi", "price": 48000},
    {"id": 10, "title": "Cho Tôi Xin Một Vé Đi Tuổi Thơ", "author": "Nguyễn Nhật Ánh", "category": "Tiểu thuyết", "price": 75000},
]