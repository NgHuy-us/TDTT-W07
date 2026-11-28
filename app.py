# Trang chủ web bán sách - Flask (chạy: pip install flask  ->  python app.py)
from flask import Flask, render_template_string
from buyer import buyer  # phần Người mua (Sơn)

app = Flask(__name__)
app.secret_key = "doi-khoa-bi-mat-nay"  # cần cho session giỏ hàng
app.register_blueprint(buyer)

# ---------------- DỮ LIỆU MẪU ----------------
SHOP = {
    "name": "SÁCH CỦA BẠN",
    "slogan": "Giữ gìn tri thức - Kết nối giá trị",
    "address": "Địa chỉ cửa hàng của bạn",
    "hours": "8h00 đến 21h00",
}

MENU = ["Trang chủ", "Giới thiệu", "Thu mua sách cũ", "Tin về sách", "Liên hệ"]

CATEGORIES = [
    ("📖", "Văn học"), ("🏛️", "Lịch sử"), ("🎨", "Truyện tranh"),
    ("💎", "Sách hiếm"), ("✍️", "Có chữ ký"), ("🌍", "Ngoại văn"),
]

BEST_SELLERS = [
    {"title": "Âm thanh và cuồng nộ", "author": "William Faulkner", "price": 1500000},
    {"title": "Tình cao thượng (bản đặc biệt)", "author": "Nguyễn Mạnh Côn", "price": None},
    {"title": "Combo truyện tranh 70 tập", "author": "Nhiều tác giả", "price": 1050000},
    {"title": "Số đỏ (bản in 1936)", "author": "Vũ Trọng Phụng", "price": 850000},
    {"title": "Dế mèn phiêu lưu ký", "author": "Tô Hoài", "price": 120000},
]

NEW_BOOKS = [
    {"title": "Truyện Kiều (bản chú giải)", "author": "Nguyễn Du", "price": 250000},
    {"title": "Tuổi thơ dữ dội", "author": "Phùng Quán", "price": 180000},
    {"title": "Vang bóng một thời", "author": "Nguyễn Tuân", "price": 320000},
    {"title": "Nỗi buồn chiến tranh", "author": "Bảo Ninh", "price": 210000},
    {"title": "Đất rừng phương Nam", "author": "Đoàn Giỏi", "price": 150000},
]

NEWS = [
    {"title": "Cách bảo quản sách cũ không bị ố vàng", "date": "Thứ Hai, 16/11/2026"},
    {"title": "5 cuốn sách hiếm đáng sưu tầm năm nay", "date": "Thứ Năm, 12/11/2026"},
    {"title": "Hành trình một cuốn sách cũ tìm chủ mới", "date": "Chủ Nhật, 08/11/2026"},
]

COVER_COLORS = ["#7a5c3e", "#2f5d50", "#8a3b2e", "#3e4a6b", "#6b5a2e"]


# Định dạng giá: 1500000 -> "1.500.000 đ", None -> "Liên hệ"
@app.template_filter("vnd")
def vnd(price):
    if price is None:
        return "Liên hệ"
    return f"{price:,.0f}".replace(",", ".") + " đ"


# ---------------- GIAO DIỆN ----------------
TEMPLATE = """
<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{{ shop.name }} - Trang chủ</title>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
  :root{
    --green:#0E4A2F; --green-2:#0B3D27; --gold:#D4A62A; --gold-2:#E9C35A;
    --cream:#F7F3EA; --gray:#F2F2F2; --text:#2B2B2B; --muted:#6b6b6b;
  }
  *{margin:0;padding:0;box-sizing:border-box}
  body{font-family:'Montserrat',sans-serif;color:var(--text);background:#fff}
  a{color:inherit;text-decoration:none}
  .container{max-width:1200px;margin:0 auto;padding:0 16px}

  /* Thanh trên cùng */
  .topbar{background:var(--cream);font-size:14px;padding:10px 0}
  .topbar .container{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
  .topbar span+span{border-left:1px solid #ccc;margin-left:8px;padding-left:8px}

  /* Header */
  .header .container{display:flex;align-items:center;gap:32px;padding:18px 16px}
  .logo{display:flex;align-items:center;gap:12px}
  .logo-circle{width:84px;height:84px;border-radius:50%;background:var(--green);
    border:3px solid var(--gold);display:grid;place-items:center;color:var(--gold);
    font-weight:800;font-size:28px}
  .logo h1{color:var(--green);font-size:24px;letter-spacing:2px}
  .logo p{color:var(--gold);font-size:13px}
  .search{flex:1;display:flex;align-items:center;border:2px solid var(--gold);
    border-radius:30px;padding:4px 4px 4px 18px}
  .search input{flex:1;border:none;outline:none;font:inherit;font-size:16px;padding:8px}
  .search button{background:var(--green);color:#fff;border:none;border-radius:24px;
    padding:12px 28px;font:inherit;font-size:16px;cursor:pointer}
  .icons{display:flex;gap:12px}
  .icon-box{border:1px solid #ddd;border-radius:16px;padding:10px 20px;text-align:center;
    font-size:13px;color:var(--muted);position:relative;cursor:pointer}
  .icon-box b{font-size:22px;display:block;color:var(--text)}
  .badge{position:absolute;top:6px;right:12px;background:var(--gold);color:var(--text);
    border-radius:50%;width:20px;height:20px;font-size:12px;font-weight:700;display:grid;place-items:center}

  /* Menu */
  .nav{background:var(--green)}
  .nav .container{display:flex;align-items:center;gap:8px;padding:10px 16px}
  .btn-cat{background:var(--gold);color:var(--green);border:none;border-radius:14px;
    padding:12px 20px;font:inherit;font-weight:700;cursor:pointer;white-space:nowrap}
  .nav ul{display:flex;flex:1;list-style:none;justify-content:space-around}
  .nav li a{color:#fff;font-weight:600;text-transform:uppercase;padding:8px 6px}
  .nav li a.active,.nav li a:hover{color:var(--gold);border-bottom:2px solid var(--gold)}
  .menu-toggle{display:none;background:none;border:none;color:#fff;font-size:26px;cursor:pointer}

  /* Banner */
  .hero{background:var(--green);color:#fff;border-radius:12px;margin:28px auto;
    display:flex;align-items:center;gap:32px;padding:48px}
  .hero h2{font-size:42px;font-weight:800;line-height:1.2}
  .hero h2 span,.gold{color:var(--gold-2)}
  .hero p{margin:18px 0 28px;font-size:18px;line-height:1.6;max-width:560px}
  .hero-img{flex:0 0 320px;height:260px;border-radius:12px;font-size:120px;
    background:var(--green-2);display:grid;place-items:center}
  .btns{display:flex;gap:16px;flex-wrap:wrap}
  .btn{padding:16px 34px;border-radius:10px;font-weight:700;font-size:16px;cursor:pointer;font-family:inherit}
  .btn-gold{background:var(--gold);color:var(--green);border:2px solid var(--gold)}
  .btn-outline{background:transparent;color:#fff;border:2px solid #fff}
  .btn:hover{opacity:.9}

  /* Tiêu đề mục */
  section{margin:44px auto}
  .sec-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:20px}
  .sec-head h3{color:var(--green);font-size:26px;font-weight:800;text-transform:uppercase}
  .sec-head a{color:var(--gold);font-weight:600}

  /* Danh mục */
  .cats{display:grid;grid-template-columns:repeat(6,1fr);gap:16px}
  .cat{background:var(--gray);border:2px solid transparent;border-radius:12px;
    padding:22px 10px;text-align:center;font-weight:600;transition:.2s}
  .cat div{font-size:36px;margin-bottom:8px}
  .cat:hover{border-color:var(--gold);transform:translateY(-3px)}

  /* Thẻ sách */
  .grid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}

  /* Bố cục 2 cột: nội dung chính + cột Sách bán chạy */
  .layout{display:grid;grid-template-columns:1fr 340px;gap:32px;align-items:start}
  .layout section:first-child{margin-top:0}
  .sidebar{border:1px solid #e5e5e5;border-radius:8px;padding:20px;position:sticky;top:16px}
  .sidebar h3{color:var(--green);font-size:24px;font-weight:800;text-transform:uppercase;margin-bottom:18px}
  .side-item{display:flex;gap:16px;padding:14px 0;border-bottom:1px solid #eee}
  .side-item:last-child{border-bottom:none}
  .side-cover{flex:0 0 90px;height:120px;border-radius:4px;box-shadow:0 2px 8px rgba(0,0,0,.15)}
  .side-item h4{color:var(--green);font-size:15px;font-weight:500;text-transform:uppercase;line-height:1.5;margin-bottom:10px}
  .side-item .price{font-size:20px}
  .book{transition:.2s}
  .book:hover{transform:translateY(-4px)}
  .cover{aspect-ratio:3/4;border-radius:8px;display:flex;align-items:flex-end;
    padding:12px;color:#fff;font-weight:700;font-size:14px;box-shadow:0 4px 12px rgba(0,0,0,.15)}
  .book h4{color:var(--green);font-size:15px;font-weight:600;text-transform:uppercase;
    margin:12px 0 10px;line-height:1.4}
  .price{color:var(--gold);font-weight:800;font-size:20px}

  /* Khối thu mua */
  .buy-box{background:var(--green);color:#fff;border-radius:12px;padding:44px}
  .buy-box h3{font-size:36px;font-weight:800;margin-bottom:16px}
  .buy-box p{font-size:18px;line-height:1.7;max-width:760px;margin-bottom:28px}
  .buy-box .hours{margin-top:24px;font-size:17px}

  /* Tin tức */
  .news{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
  .news-card{border:1px solid #e5e5e5;border-radius:12px;overflow:hidden}
  .news-img{height:170px;background:var(--cream);display:grid;place-items:center;font-size:60px}
  .news-body{padding:18px}
  .news-body h4{color:var(--green);margin-bottom:8px;line-height:1.4}
  .news-body small{color:var(--muted)}
  .news-body a{display:block;margin-top:12px;color:var(--gold);font-weight:600}

  /* Footer */
  footer{background:var(--green);color:#fff;margin-top:60px;padding:48px 0 0}
  .foot{display:grid;grid-template-columns:1.4fr 1fr 1fr 1.2fr;gap:32px}
  footer h5{color:var(--gold);font-size:16px;margin-bottom:14px;text-transform:uppercase}
  footer li{list-style:none;margin-bottom:10px;opacity:.9}
  .copy{text-align:center;border-top:1px solid rgba(255,255,255,.2);margin-top:36px;padding:18px;font-size:14px}

  /* Nút nổi */
  .float{position:fixed;right:20px;bottom:120px;display:flex;flex-direction:column;gap:12px}
  .float a{width:50px;height:50px;border-radius:12px;display:grid;place-items:center;
    color:#fff;font-weight:700;font-size:13px;box-shadow:0 4px 10px rgba(0,0,0,.2)}
  .f-map{background:#1E73E8;font-size:22px!important}
  .f-zalo{background:var(--gold)}

  /* Responsive */
  @media (max-width:992px){
    .header .container{flex-wrap:wrap}
    .search{order:3;flex-basis:100%}
    .grid{grid-template-columns:repeat(3,1fr)}
    .layout{grid-template-columns:1fr}
    .sidebar{position:static}
    .cats{grid-template-columns:repeat(3,1fr)}
    .hero-img{display:none}
    .foot{grid-template-columns:1fr 1fr}
  }
  @media (max-width:600px){
    .topbar .right,.topbar span+span{display:none}
    .menu-toggle{display:block}
    .nav ul{display:none;flex-direction:column;position:absolute;left:0;right:0;top:100%;
      background:var(--green);padding:10px 16px}
    .nav ul.open{display:flex}
    .nav .container{position:relative}
    .nav li{padding:10px 0}
    .grid{grid-template-columns:repeat(2,1fr)}
    .news{grid-template-columns:1fr}
    .hero,.buy-box{padding:28px}
    .hero h2{font-size:30px}
    .foot{grid-template-columns:1fr}
    .logo-circle{width:60px;height:60px;font-size:20px}
    .logo h1{font-size:18px}
  }
</style>
</head>
<body>

<!-- 1. Thanh trên cùng -->
<div class="topbar">
  <div class="container">
    <div><span>✓ Hỗ trợ 24/24</span><span>Mua sách cũ với giá cao tại nhà</span></div>
    <div class="right">📍 {{ shop.address }}</div>
  </div>
</div>

<!-- 2. Header -->
<header class="header">
  <div class="container">
    <a href="#" class="logo">
      <div class="logo-circle">{{ shop.name[:1] }}</div>
      <div><h1>{{ shop.name }}</h1><p>{{ shop.slogan }}</p></div>
    </a>
    <form class="search" onsubmit="return false">
      🔍 <input type="text" placeholder="Bạn tìm sách gì?">
      <button>Tìm kiếm</button>
    </form>
    <div class="icons">
      <div class="icon-box"><b>👤</b>Đăng nhập</div>
      <a href="/gio-hang" class="icon-box"><b>🛍️</b>Giỏ hàng<span class="badge" id="cart">0</span></a>
    </div>
  </div>
</header>

<!-- 3. Menu -->
<nav class="nav">
  <div class="container">
    <button class="btn-cat">☰ DANH MỤC ▾</button>
    <button class="menu-toggle" onclick="document.getElementById('menu').classList.toggle('open')">☰</button>
    <ul id="menu">
      {% for item in menu %}
      <li><a href="#" class="{{ 'active' if loop.first }}">{{ item }}</a></li>
      {% endfor %}
    </ul>
  </div>
</nav>

<main class="container">

  <!-- 4. Banner -->
  <div class="hero">
    <div>
      <h2>Sách cũ –<br><span>Giá trị không cũ</span></h2>
      <p>Hàng ngàn đầu sách cũ, sách hiếm, sách có chữ ký tác giả được tuyển chọn và bảo quản cẩn thận.</p>
      <div class="btns">
        <a href="/sach" class="btn btn-gold" style="display:inline-block">Mua sách ngay</a>
        <button class="btn btn-outline">Bán sách cho chúng tôi</button>
      </div>
    </div>
    <div class="hero-img">📚</div>
  </div>

  <div class="layout">
  <div class="main-col">

  <!-- 5. Danh mục -->
  <section>
    <div class="sec-head"><h3>Danh mục nổi bật</h3></div>
    <div class="cats">
      {% for icon, name in categories %}
      <a href="#" class="cat"><div>{{ icon }}</div>{{ name }}</a>
      {% endfor %}
    </div>
  </section>

  <!-- 7. Sách mới về -->
  {% for title, books in [("Sách mới về", new)] %}
  <section>
    <div class="sec-head"><h3>{{ title }}</h3><a href="#">Xem tất cả ›</a></div>
    <div class="grid">
      {% for b in books %}
      <div class="book">
        <div class="cover" style="background:{{ colors[loop.index0 % colors|length] }}">{{ b.title }}</div>
        <h4>{{ b.title }} - {{ b.author }}</h4>
        <div class="price">{{ b.price|vnd }}</div>
      </div>
      {% endfor %}
    </div>
  </section>
  {% endfor %}

  <!-- 8. Thu mua sách cũ -->
  <section class="buy-box">
    <h3>Tủ sách cũ nhà bạn <span class="gold">đáng giá bao nhiêu?</span></h3>
    <p>Sách cũ chất đầy tủ, bỏ thì tiếc, giữ thì chật nhà. Gửi ảnh cho chúng tôi để được báo giá từng cuốn.
       Ưng giá mới bán: cửa hàng đến tận nhà lấy sách, trả tiền ngay.</p>
    <div class="btns">
      <button class="btn btn-gold">Đăng ký bán sách</button>
      <button class="btn btn-outline">Gửi ảnh sách qua Zalo</button>
    </div>
    <div class="hours">Mở cửa <b class="gold">{{ shop.hours }}</b> hằng ngày</div>
  </section>

  <!-- 10. Tin về sách -->
  <section>
    <div class="sec-head"><h3>Tin về sách</h3><a href="#">Xem tất cả ›</a></div>
    <div class="news">
      {% for n in news %}
      <div class="news-card">
        <div class="news-img">📰</div>
        <div class="news-body"><h4>{{ n.title }}</h4><small>{{ n.date }}</small><a href="#">Đọc tiếp ›</a></div>
      </div>
      {% endfor %}
    </div>
  </section>

  </div><!-- hết main-col -->

  <!-- 6. Cột phải: SÁCH BÁN CHẠY -->
  <aside class="sidebar">
    <h3>Sách bán chạy</h3>
    {% for b in best %}
    <a href="#" class="side-item">
      <div class="side-cover" style="background:{{ colors[loop.index0 % colors|length] }}"></div>
      <div>
        <h4>{{ b.title }} - {{ b.author }}</h4>
        <div class="price">{{ b.price|vnd }}</div>
      </div>
    </a>
    {% endfor %}
  </aside>
  </div><!-- hết layout -->
</main>

<!-- 11. Footer -->
<footer>
  <div class="container foot">
    <div><h5>{{ shop.name }}</h5><p style="opacity:.9;line-height:1.6">{{ shop.slogan }}</p></div>
    <div><h5>Về chúng tôi</h5><ul><li>Giới thiệu</li><li>Tin về sách</li><li>Tuyển dụng</li></ul></div>
    <div><h5>Chính sách</h5><ul><li>Đổi trả</li><li>Vận chuyển</li><li>Bảo mật</li></ul></div>
    <div><h5>Liên hệ</h5><ul><li>📍 {{ shop.address }}</li><li>🕗 {{ shop.hours }}</li><li>Facebook · Zalo</li></ul></div>
  </div>
  <div class="copy">© 2026 {{ shop.name }}. All rights reserved.</div>
</footer>

<!-- 12. Nút nổi (không có nút gọi điện) -->
<div class="float">
  <a href="#" class="f-map">📍</a>
  <a href="#" class="f-zalo">Zalo</a>
</div>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(
        TEMPLATE,
        shop=SHOP, menu=MENU, categories=CATEGORIES,
        best=BEST_SELLERS, new=NEW_BOOKS, news=NEWS, colors=COVER_COLORS,
    )


if __name__ == "__main__":
    app.run(debug=True) 