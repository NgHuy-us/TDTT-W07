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

def normalize(text):
    """Chuyển về chữ thường, bỏ dấu tiếng Việt để tìm kiếm không phân biệt dấu."""
    text = text.replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFD", text)
    text = "".join(ch for ch in text if unicodedata.category(ch) != "Mn")
    return text.lower().strip()


def search_books(keyword="", category=None, min_price=None, max_price=None):
    """Tìm sách theo từ khóa (tên/tác giả), thể loại và khoảng giá."""
    kw = normalize(keyword)
    cat = normalize(category) if category else None
    results = []
    for book in BOOKS:
        haystack = normalize(book["title"] + " " + book["author"])
        if kw and not all(word in haystack for word in kw.split()):
            continue
        if cat and cat != normalize(book["category"]):
            continue
        if min_price is not None and book["price"] < min_price:
            continue
        if max_price is not None and book["price"] > max_price:
            continue
        results.append(book)
    return results

def print_results(results):
    if not results:
        print("Không tìm thấy sách phù hợp.")
        return
    print(f"Tìm thấy {len(results)} sách:")
    for b in results:
        print(f"  [{b['id']:>2}] {b['title']} - {b['author']} ({b['category']}) - {b['price']:,}đ")
 
 
def interactive():
    print("=== TÌM KIẾM SÁCH === (gõ 'q' để thoát)")
    while True:
        keyword = input("Từ khóa (tên sách/tác giả): ").strip()
        if keyword.lower() == "q":
            break
        category = input("Thể loại (Enter để bỏ qua): ").strip() or None
        print_results(search_books(keyword, category))
        print()
 
 
def main():
    parser = argparse.ArgumentParser(description="Tìm kiếm sách")
    parser.add_argument("keyword", nargs="?", default=None, help="Từ khóa: tên sách hoặc tác giả")
    parser.add_argument("-c", "--category", help="Lọc theo thể loại")
    parser.add_argument("--min-price", type=int, help="Giá tối thiểu")
    parser.add_argument("--max-price", type=int, help="Giá tối đa")
    args = parser.parse_args()
 
    if args.keyword is None and not args.category and args.min_price is None and args.max_price is None:
        interactive()
    else:
        print_results(search_books(args.keyword or "", args.category, args.min_price, args.max_price))
 
 
if __name__ == "__main__":
    main()