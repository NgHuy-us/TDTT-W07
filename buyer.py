# Phần dành cho NGƯỜI MUA (Sơn): xem sách, lọc, chi tiết, giỏ hàng, thanh toán
# Dùng Blueprint để tách riêng, ít đụng vào app.py -> hạn chế conflict khi merge.
from flask import (Blueprint, render_template_string, request, session,
                   redirect, url_for, flash, abort)

buyer = Blueprint("buyer", __name__)

# ---------------- DỮ LIỆU MẪU (sau này nối với phần Người bán) ----------------
CATALOG = [
    {"id": 1, "title": "Âm thanh và cuồng nộ", "author": "William Faulkner", "price": 1500000, "cat": "Ngoại văn", "desc": "Tiểu thuyết kinh điển của văn học Mỹ, bản dịch tiếng Việt, tình trạng tốt."},
    {"id": 2, "title": "Tình cao thượng (bản đặc biệt)", "author": "Nguyễn Mạnh Côn", "price": None, "cat": "Sách hiếm", "desc": "Bản đặc biệt, số lượng rất ít. Vui lòng liên hệ cửa hàng để được báo giá."},
    {"id": 3, "title": "Combo truyện tranh 70 tập", "author": "Nhiều tác giả", "price": 1050000, "cat": "Truyện tranh", "desc": "Trọn bộ 70 tập, giữ gìn cẩn thận, đủ tập."},
    {"id": 4, "title": "Số đỏ (bản in 1936)", "author": "Vũ Trọng Phụng", "price": 850000, "cat": "Sách hiếm", "desc": "Bản in năm 1936, giấy ngả vàng tự nhiên, rất đáng sưu tầm."},
    {"id": 5, "title": "Dế mèn phiêu lưu ký", "author": "Tô Hoài", "price": 120000, "cat": "Văn học", "desc": "Tác phẩm thiếu nhi kinh điển của Tô Hoài."},
    {"id": 6, "title": "Truyện Kiều (bản chú giải)", "author": "Nguyễn Du", "price": 250000, "cat": "Văn học", "desc": "Bản chú giải đầy đủ, phù hợp học tập và sưu tầm."},
    {"id": 7, "title": "Tuổi thơ dữ dội", "author": "Phùng Quán", "price": 180000, "cat": "Văn học", "desc": "Tiểu thuyết về tuổi thơ trong kháng chiến."},
    {"id": 8, "title": "Vang bóng một thời", "author": "Nguyễn Tuân", "price": 320000, "cat": "Văn học", "desc": "Tuyển tập truyện ngắn đặc sắc của Nguyễn Tuân."},
    {"id": 9, "title": "Nỗi buồn chiến tranh", "author": "Bảo Ninh", "price": 210000, "cat": "Lịch sử", "desc": "Tiểu thuyết nổi tiếng về chiến tranh và con người."},
    {"id": 10, "title": "Đất rừng phương Nam", "author": "Đoàn Giỏi", "price": 150000, "cat": "Văn học", "desc": "Câu chuyện phiêu lưu ở miền Tây Nam Bộ."},
]
CATEGORY_LIST = ["Văn học", "Lịch sử", "Truyện tranh", "Sách hiếm", "Có chữ ký", "Ngoại văn"]
COVER_COLORS = ["#7a5c3e", "#2f5d50", "#8a3b2e", "#3e4a6b", "#6b5a2e"]
SHIPPING_FEE = 30000
FREE_SHIP_FROM = 500000


def get_book(book_id):
    return next((b for b in CATALOG if b["id"] == book_id), None)


def cover(book):
    return COVER_COLORS[book["id"] % len(COVER_COLORS)]


def vnd(price):
    if price is None:
        return "Liên hệ"
    return f"{price:,.0f}".replace(",", ".") + " đ"


# ---------------- GIỎ HÀNG (lưu trong session) ----------------
def cart_items():
    """Trả về (danh sách dòng, tổng tiền hàng, tổng số lượng)."""
    cart = session.get("cart", {})
    rows, total, count = [], 0, 0
    for sid, qty in cart.items():
        book = get_book(int(sid))
        if not book or book["price"] is None:
            continue
        line = book["price"] * qty
        rows.append({"book": book, "qty": qty, "line": line})
        total += line
        count += qty
    return rows, total, count


def shipping_for(total):
    return 0 if total == 0 or total >= FREE_SHIP_FROM else SHIPPING_FEE


@buyer.app_context_processor
def inject_cart_count():
    return {"cart_count": cart_items()[2], "vnd": vnd, "cover": cover}


# ---------------- GIAO DIỆN CHUNG ----------------
BASE = """
<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{% block title %}Sách{% endblock %} - SÁCH CỦA BẠN</title>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
  :root{--green:#0E4A2F;--green-2:#0B3D27;--gold:#D4A62A;--gold-2:#E9C35A;
    --cream:#F7F3EA;--gray:#F2F2F2;--text:#2B2B2B;--muted:#6b6b6b}
  *{margin:0;padding:0;box-sizing:border-box}
  body{font-family:'Montserrat',sans-serif;color:var(--text);background:#fff}
  a{color:inherit;text-decoration:none}
  .container{max-width:1200px;margin:0 auto;padding:0 16px}
  .topbar{background:var(--cream);font-size:14px;padding:10px 0}
  .header .container{display:flex;align-items:center;gap:32px;padding:18px 16px}
  .logo{display:flex;align-items:center;gap:12px}
  .logo-circle{width:60px;height:60px;border-radius:50%;background:var(--green);border:3px solid var(--gold);
    display:grid;place-items:center;color:var(--gold);font-weight:800;font-size:22px}
  .logo h1{color:var(--green);font-size:20px;letter-spacing:2px}
  .search{flex:1;display:flex;align-items:center;border:2px solid var(--gold);border-radius:30px;padding:4px 4px 4px 18px}
  .search input{flex:1;border:none;outline:none;font:inherit;font-size:16px;padding:8px}
  .search button{background:var(--green);color:#fff;border:none;border-radius:24px;padding:12px 28px;font:inherit;cursor:pointer}
  .cart-link{border:1px solid #ddd;border-radius:16px;padding:10px 20px;font-size:14px;position:relative}
  .badge{position:absolute;top:-8px;right:-8px;background:var(--gold);border-radius:50%;width:22px;height:22px;
    font-size:12px;font-weight:700;display:grid;place-items:center}
  .nav{background:var(--green)}
  .nav ul{display:flex;list-style:none;gap:36px;padding:14px 16px;max-width:1200px;margin:0 auto}
  .nav a{color:#fff;font-weight:600;text-transform:uppercase;padding:6px 0}
  .nav a.active,.nav a:hover{color:var(--gold);border-bottom:2px solid var(--gold)}
  main{padding:32px 0;min-height:60vh}
  h2.title{color:var(--green);font-size:28px;font-weight:800;text-transform:uppercase;margin-bottom:20px}
  .btn{display:inline-block;padding:14px 28px;border-radius:10px;font-weight:700;font-size:15px;cursor:pointer;
    font-family:inherit;border:2px solid var(--gold);background:var(--gold);color:var(--green)}
  .btn-outline{background:#fff;color:var(--green);border-color:var(--green)}
  .btn-sm{padding:8px 16px;font-size:14px}
  .btn[disabled]{opacity:.5;cursor:not-allowed}
  .price{color:var(--gold);font-weight:800;font-size:20px}
  .flash{background:#e8f5ee;border:1px solid var(--green);color:var(--green);padding:12px 16px;border-radius:8px;margin-bottom:20px}
  .flash.err{background:#fdecea;border-color:#b3261e;color:#b3261e}
  /* Danh sách + bộ lọc */
  .shop{display:grid;grid-template-columns:260px 1fr;gap:32px;align-items:start}
  .filter{border:1px solid #e5e5e5;border-radius:8px;padding:20px}
  .filter h3{color:var(--green);margin-bottom:12px;font-size:16px;text-transform:uppercase}
  .filter label{display:block;padding:6px 0;cursor:pointer}
  .filter input[type=text],.filter input[type=number],.filter select{width:100%;padding:8px;border:1px solid #ccc;border-radius:6px;font:inherit;margin-bottom:10px}
  .filter .row{display:flex;gap:8px}
  .filter hr{border:none;border-top:1px solid #eee;margin:16px 0}
  .grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
  .book{transition:.2s}.book:hover{transform:translateY(-4px)}
  .cover{aspect-ratio:3/4;border-radius:8px;display:flex;align-items:flex-end;padding:12px;color:#fff;
    font-weight:700;font-size:14px;box-shadow:0 4px 12px rgba(0,0,0,.15)}
  .book h4{color:var(--green);font-size:15px;font-weight:600;text-transform:uppercase;margin:12px 0 8px;line-height:1.4}
  .book small{color:var(--muted);display:block;margin-bottom:6px}
  .tag{display:inline-block;background:var(--gray);border-radius:20px;padding:4px 12px;font-size:12px;font-weight:600}
  .empty{padding:60px 0;text-align:center;color:var(--muted)}
  /* Chi tiết */
  .detail{display:grid;grid-template-columns:340px 1fr;gap:40px}
  .detail .cover{font-size:18px}
  .detail h2{color:var(--green);font-size:30px;text-transform:uppercase;margin-bottom:8px}
  .detail .price{font-size:30px;margin:16px 0}
  .detail p{line-height:1.7;margin-bottom:20px}
  .qty{width:70px;padding:12px;border:1px solid #ccc;border-radius:8px;font:inherit}
  /* Giỏ hàng / thanh toán */
  table{width:100%;border-collapse:collapse}
  th,td{padding:14px 10px;border-bottom:1px solid #eee;text-align:left;vertical-align:middle}
  th{color:var(--green);text-transform:uppercase;font-size:13px}
  .mini{display:inline-block;width:44px;height:58px;border-radius:4px;vertical-align:middle;margin-right:12px}
  .summary{border:1px solid #e5e5e5;border-radius:8px;padding:24px}
  .summary .line{display:flex;justify-content:space-between;padding:8px 0}
  .summary .total{border-top:2px solid var(--green);margin-top:8px;padding-top:14px;font-weight:800;font-size:20px;color:var(--green)}
  .two{display:grid;grid-template-columns:1fr 360px;gap:32px;align-items:start}
  .form-row{margin-bottom:16px}
  .form-row label{display:block;font-weight:600;margin-bottom:6px}
  .form-row input,.form-row textarea{width:100%;padding:12px;border:1px solid #ccc;border-radius:8px;font:inherit}
  .pay{display:block;border:1px solid #ddd;border-radius:8px;padding:12px;margin-bottom:8px;cursor:pointer}
  footer{background:var(--green);color:#fff;padding:28px 0;text-align:center;font-size:14px}
  @media(max-width:992px){.shop,.detail,.two{grid-template-columns:1fr}.grid{grid-template-columns:repeat(2,1fr)}
    .header .container{flex-wrap:wrap}.search{order:3;flex-basis:100%}}
  @media(max-width:600px){.nav ul{gap:16px;overflow-x:auto;font-size:13px}}
</style>
</head>
<body>
<div class="topbar"><div class="container">✓ Hỗ trợ 24/24 &nbsp;|&nbsp; Mua sách cũ với giá cao tại nhà</div></div>
<header class="header"><div class="container">
  <a href="/" class="logo"><div class="logo-circle">S</div><div><h1>SÁCH CỦA BẠN</h1></div></a>
  <form class="search" action="{{ url_for('buyer.shop') }}" method="get">
    🔍 <input type="text" name="q" value="{{ request.args.get('q','') }}" placeholder="Bạn tìm sách gì?">
    <button>Tìm kiếm</button>
  </form>
  <a href="{{ url_for('buyer.cart') }}" class="cart-link">🛍️ Giỏ hàng<span class="badge">{{ cart_count }}</span></a>
</div></header>
<nav class="nav"><ul>
  <li><a href="/">Trang chủ</a></li>
  <li><a href="{{ url_for('buyer.shop') }}" class="{{ 'active' if request.endpoint=='buyer.shop' }}">Mua sách</a></li>
  <li><a href="{{ url_for('buyer.cart') }}" class="{{ 'active' if request.endpoint=='buyer.cart' }}">Giỏ hàng</a></li>
</ul></nav>
<main class="container">
  {% with msgs = get_flashed_messages(with_categories=true) %}
    {% for cat, m in msgs %}<div class="flash {{ 'err' if cat=='error' }}">{{ m }}</div>{% endfor %}
  {% endwith %}
  {% block content %}{% endblock %}
</main>
<footer>© 2026 SÁCH CỦA BẠN. All rights reserved.</footer>
</body>
</html>
"""

SHOP_PAGE = """
{% extends base %}
{% block title %}Mua sách{% endblock %}
{% block content %}
<h2 class="title">Mua sách</h2>
<div class="shop">
  <form class="filter" method="get">
    <h3>Tìm kiếm</h3>
    <input type="text" name="q" value="{{ f.q }}" placeholder="Tên sách, tác giả">
    <hr>
    <h3>Thể loại</h3>
    <label><input type="radio" name="cat" value="" {{ 'checked' if not f.cat }}> Tất cả</label>
    {% for c in categories %}
    <label><input type="radio" name="cat" value="{{ c }}" {{ 'checked' if f.cat==c }}> {{ c }}</label>
    {% endfor %}
    <hr>
    <h3>Khoảng giá (đ)</h3>
    <div class="row">
      <input type="number" name="min" min="0" value="{{ f.min }}" placeholder="Từ">
      <input type="number" name="max" min="0" value="{{ f.max }}" placeholder="Đến">
    </div>
    <h3>Sắp xếp</h3>
    <select name="sort">
      <option value="" {{ 'selected' if not f.sort }}>Mới nhất</option>
      <option value="asc" {{ 'selected' if f.sort=='asc' }}>Giá tăng dần</option>
      <option value="desc" {{ 'selected' if f.sort=='desc' }}>Giá giảm dần</option>
    </select>
    <button class="btn btn-sm" style="width:100%">Áp dụng bộ lọc</button>
    <a href="{{ url_for('buyer.shop') }}" style="display:block;text-align:center;margin-top:10px;color:var(--muted)">Xóa bộ lọc</a>
  </form>
  <div>
    <p style="margin-bottom:16px;color:var(--muted)">{{ books|length }} cuốn sách</p>
    {% if books %}
    <div class="grid">
      {% for b in books %}
      <div class="book">
        <a href="{{ url_for('buyer.detail', book_id=b.id) }}">
          <div class="cover" style="background:{{ cover(b) }}">{{ b.title }}</div>
          <h4>{{ b.title }}</h4>
        </a>
        <small>{{ b.author }}</small>
        <span class="tag">{{ b.cat }}</span>
        <div class="price" style="margin:10px 0">{{ vnd(b.price) }}</div>
        {% if b.price is not none %}
        <form method="post" action="{{ url_for('buyer.add_to_cart', book_id=b.id) }}">
          <button class="btn btn-sm">+ Thêm vào giỏ</button>
        </form>
        {% else %}
        <a class="btn btn-sm btn-outline" href="{{ url_for('buyer.detail', book_id=b.id) }}">Xem chi tiết</a>
        {% endif %}
      </div>
      {% endfor %}
    </div>
    {% else %}
    <div class="empty">Không tìm thấy sách phù hợp. Thử đổi bộ lọc nhé.</div>
    {% endif %}
  </div>
</div>
{% endblock %}
"""

DETAIL_PAGE = """
{% extends base %}
{% block title %}{{ b.title }}{% endblock %}
{% block content %}
<p style="margin-bottom:20px"><a href="{{ url_for('buyer.shop') }}">← Quay lại danh sách</a></p>
<div class="detail">
  <div class="cover" style="background:{{ cover(b) }}">{{ b.title }}</div>
  <div>
    <h2>{{ b.title }}</h2>
    <small style="color:var(--muted)">Tác giả: {{ b.author }}</small> &nbsp; <span class="tag">{{ b.cat }}</span>
    <div class="price">{{ vnd(b.price) }}</div>
    <p>{{ b.desc }}</p>
    {% if b.price is not none %}
    <form method="post" action="{{ url_for('buyer.add_to_cart', book_id=b.id) }}">
      <input class="qty" type="number" name="qty" value="1" min="1" max="99">
      <button class="btn">+ Thêm vào giỏ</button>
      <button class="btn btn-outline" name="buy_now" value="1">Mua ngay</button>
    </form>
    {% else %}
    <p>Cuốn này chưa có giá niêm yết. Vui lòng liên hệ cửa hàng qua Zalo để được báo giá.</p>
    <button class="btn" disabled>Liên hệ để mua</button>
    {% endif %}
  </div>
</div>
{% endblock %}
"""

CART_PAGE = """
{% extends base %}
{% block title %}Giỏ hàng{% endblock %}
{% block content %}
<h2 class="title">Giỏ hàng</h2>
{% if rows %}
<div class="two">
  <table>
    <tr><th>Sách</th><th>Đơn giá</th><th>Số lượng</th><th>Thành tiền</th><th></th></tr>
    {% for r in rows %}
    <tr>
      <td><span class="mini" style="background:{{ cover(r.book) }}"></span>
          <a href="{{ url_for('buyer.detail', book_id=r.book.id) }}"><b>{{ r.book.title }}</b></a></td>
      <td>{{ vnd(r.book.price) }}</td>
      <td>
        <form method="post" action="{{ url_for('buyer.update_cart', book_id=r.book.id) }}">
          <input class="qty" style="width:64px;padding:8px" type="number" name="qty" value="{{ r.qty }}" min="1" max="99">
          <button class="btn btn-sm btn-outline">Cập nhật</button>
        </form>
      </td>
      <td class="price" style="font-size:16px">{{ vnd(r.line) }}</td>
      <td><form method="post" action="{{ url_for('buyer.remove_from_cart', book_id=r.book.id) }}">
          <button class="btn btn-sm btn-outline">Xóa</button></form></td>
    </tr>
    {% endfor %}
  </table>
  <div class="summary">
    <div class="line"><span>Tiền hàng</span><span>{{ vnd(total) }}</span></div>
    <div class="line"><span>Phí giao hàng</span><span>{{ 'Miễn phí' if ship==0 else vnd(ship) }}</span></div>
    {% if ship > 0 %}<small style="color:var(--muted)">Miễn phí giao hàng cho đơn từ {{ vnd(free_from) }}</small>{% endif %}
    <div class="line total"><span>Tổng cộng</span><span>{{ vnd(total + ship) }}</span></div>
    <a class="btn" style="display:block;text-align:center;margin-top:16px" href="{{ url_for('buyer.checkout') }}">Thanh toán</a>
    <a style="display:block;text-align:center;margin-top:12px;color:var(--muted)" href="{{ url_for('buyer.shop') }}">Tiếp tục mua sách</a>
  </div>
</div>
{% else %}
<div class="empty">
  <p style="font-size:48px">🛍️</p>
  <p style="margin:12px 0 20px">Giỏ hàng của bạn đang trống.</p>
  <a class="btn" href="{{ url_for('buyer.shop') }}">Đi chọn sách</a>
</div>
{% endif %}
{% endblock %}
"""

CHECKOUT_PAGE = """
{% extends base %}
{% block title %}Thanh toán{% endblock %}
{% block content %}
<h2 class="title">Thanh toán</h2>
<form method="post" class="two">
  <div>
    <div class="form-row"><label>Họ và tên *</label><input name="name" value="{{ form.name }}" required></div>
    <div class="form-row"><label>Số điện thoại *</label><input name="phone" value="{{ form.phone }}" required placeholder="09xxxxxxxx"></div>
    <div class="form-row"><label>Địa chỉ nhận hàng *</label><input name="address" value="{{ form.address }}" required></div>
    <div class="form-row"><label>Ghi chú</label><textarea name="note" rows="3">{{ form.note }}</textarea></div>
    <div class="form-row"><label>Phương thức thanh toán</label>
      <label class="pay"><input type="radio" name="payment" value="cod" checked> Thanh toán khi nhận hàng (COD)</label>
      <label class="pay"><input type="radio" name="payment" value="bank"> Chuyển khoản ngân hàng</label>
    </div>
  </div>
  <div class="summary">
    <h3 style="color:var(--green);margin-bottom:12px">Đơn hàng</h3>
    {% for r in rows %}
    <div class="line"><span>{{ r.book.title }} × {{ r.qty }}</span><span>{{ vnd(r.line) }}</span></div>
    {% endfor %}
    <div class="line" style="border-top:1px solid #eee;margin-top:8px"><span>Phí giao hàng</span><span>{{ 'Miễn phí' if ship==0 else vnd(ship) }}</span></div>
    <div class="line total"><span>Tổng cộng</span><span>{{ vnd(total + ship) }}</span></div>
    <button class="btn" style="width:100%;margin-top:16px">Đặt hàng</button>
  </div>
</form>
{% endblock %}
"""

SUCCESS_PAGE = """
{% extends base %}
{% block title %}Đặt hàng thành công{% endblock %}
{% block content %}
<div class="empty">
  <p style="font-size:56px">✅</p>
  <h2 class="title" style="margin-top:12px">Đặt hàng thành công!</h2>
  <p>Mã đơn hàng: <b>#{{ order.id }}</b> · Tổng thanh toán: <b>{{ vnd(order.total) }}</b></p>
  <p style="margin:8px 0 24px">Cửa hàng sẽ liên hệ {{ order.name }} qua số {{ order.phone }} để xác nhận đơn.</p>
  <a class="btn" href="{{ url_for('buyer.shop') }}">Tiếp tục mua sách</a>
</div>
{% endblock %}
"""


def page(template, **ctx):
    return render_template_string(template, base=BASE_TEMPLATE_NAME, **ctx)


# render_template_string không "extends" được chuỗi trực tiếp -> đăng ký loader cho BASE
from jinja2 import DictLoader, ChoiceLoader  # noqa: E402

BASE_TEMPLATE_NAME = "buyer_base.html"


@buyer.record_once
def _register_templates(state):
    app = state.app
    app.jinja_loader = ChoiceLoader([DictLoader({BASE_TEMPLATE_NAME: BASE}), app.jinja_loader])


# ---------------- ROUTES ----------------
@buyer.route("/sach")
def shop():
    q = request.args.get("q", "").strip()
    f = {
        "q": q,
        "cat": request.args.get("cat", ""),
        "min": request.args.get("min", ""),
        "max": request.args.get("max", ""),
        "sort": request.args.get("sort", ""),
    }
    books = list(CATALOG)
    if q:
        ql = q.lower()
        books = [b for b in books if ql in b["title"].lower() or ql in b["author"].lower()]
    if f["cat"]:
        books = [b for b in books if b["cat"] == f["cat"]]
    if f["min"].isdigit():
        books = [b for b in books if b["price"] is not None and b["price"] >= int(f["min"])]
    if f["max"].isdigit():
        books = [b for b in books if b["price"] is not None and b["price"] <= int(f["max"])]
    if f["sort"] in ("asc", "desc"):
        priced = [b for b in books if b["price"] is not None]
        priced.sort(key=lambda b: b["price"], reverse=(f["sort"] == "desc"))
        books = priced + [b for b in books if b["price"] is None]
    return page(SHOP_PAGE, books=books, categories=CATEGORY_LIST, f=f)


@buyer.route("/sach/<int:book_id>")
def detail(book_id):
    b = get_book(book_id)
    if not b:
        abort(404)
    return page(DETAIL_PAGE, b=b)


@buyer.route("/gio-hang")
def cart():
    rows, total, _ = cart_items()
    return page(CART_PAGE, rows=rows, total=total, ship=shipping_for(total), free_from=FREE_SHIP_FROM)


@buyer.route("/gio-hang/them/<int:book_id>", methods=["POST"])
def add_to_cart(book_id):
    b = get_book(book_id)
    if not b or b["price"] is None:
        flash("Sách này chưa có giá, vui lòng liên hệ cửa hàng.", "error")
        return redirect(request.referrer or url_for("buyer.shop"))
    try:
        qty = max(1, min(99, int(request.form.get("qty", 1))))
    except ValueError:
        qty = 1
    cart = session.get("cart", {})
    cart[str(book_id)] = min(99, cart.get(str(book_id), 0) + qty)
    session["cart"] = cart
    if request.form.get("buy_now"):
        return redirect(url_for("buyer.checkout"))
    flash(f"Đã thêm “{b['title']}” vào giỏ hàng.")
    return redirect(request.referrer or url_for("buyer.cart"))


@buyer.route("/gio-hang/cap-nhat/<int:book_id>", methods=["POST"])
def update_cart(book_id):
    try:
        qty = int(request.form.get("qty", 1))
    except ValueError:
        qty = 1
    cart = session.get("cart", {})
    if str(book_id) in cart:
        if qty <= 0:
            cart.pop(str(book_id))
        else:
            cart[str(book_id)] = min(99, qty)
    session["cart"] = cart
    return redirect(url_for("buyer.cart"))


@buyer.route("/gio-hang/xoa/<int:book_id>", methods=["POST"])
def remove_from_cart(book_id):
    cart = session.get("cart", {})
    cart.pop(str(book_id), None)
    session["cart"] = cart
    return redirect(url_for("buyer.cart"))


@buyer.route("/thanh-toan", methods=["GET", "POST"])
def checkout():
    rows, total, _ = cart_items()
    if not rows:
        flash("Giỏ hàng đang trống, hãy chọn sách trước nhé.", "error")
        return redirect(url_for("buyer.shop"))
    ship = shipping_for(total)
    form = {k: request.form.get(k, "").strip() for k in ("name", "phone", "address", "note")}
    if request.method == "POST":
        phone_digits = "".join(ch for ch in form["phone"] if ch.isdigit())
        if not (form["name"] and form["address"]):
            flash("Vui lòng nhập đầy đủ họ tên và địa chỉ.", "error")
        elif not (9 <= len(phone_digits) <= 11):
            flash("Số điện thoại chưa hợp lệ.", "error")
        else:
            orders = session.get("orders", [])
            order = {"id": 1000 + len(orders) + 1, "name": form["name"], "phone": form["phone"],
                     "total": total + ship}
            session["orders"] = orders + [order]
            session["last_order"] = order
            session["cart"] = {}
            return redirect(url_for("buyer.success"))
    return page(CHECKOUT_PAGE, rows=rows, total=total, ship=ship, form=form)


@buyer.route("/dat-hang-thanh-cong")
def success():
    order = session.get("last_order")
    
    if not order:
        return redirect(url_for("buyer.shop"))
    return page(SUCCESS_PAGE, order=order)
