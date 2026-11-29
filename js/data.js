/* Dữ liệu và hàm dùng chung cho các trang (không cần server, lưu bằng localStorage). */

// Danh mục sách mẫu (khớp với CATALOG trong buyer.py). price = null nghĩa là "Liên hệ".
var BASE_BOOKS = [
  { id: 1, title: "Âm thanh và cuồng nộ", author: "William Faulkner", category: "Ngoại văn", price: 1500000, color: "#7a5c3e", desc: "Tiểu thuyết kinh điển của văn học Mỹ, bản dịch tiếng Việt, tình trạng tốt." },
  { id: 2, title: "Tình cao thượng (bản đặc biệt)", author: "Nguyễn Mạnh Côn", category: "Sách hiếm", price: null, color: "#2f5d50", desc: "Bản đặc biệt, số lượng rất ít. Vui lòng liên hệ cửa hàng để được báo giá." },
  { id: 3, title: "Combo truyện tranh 70 tập", author: "Nhiều tác giả", category: "Truyện tranh", price: 1050000, color: "#8a3b2e", desc: "Trọn bộ 70 tập, giữ gìn cẩn thận, đủ tập." },
  { id: 4, title: "Số đỏ (bản in 1936)", author: "Vũ Trọng Phụng", category: "Sách hiếm", price: 850000, color: "#3e4a6b", desc: "Bản in năm 1936, giấy ngả vàng tự nhiên, rất đáng sưu tầm." },
  { id: 5, title: "Dế mèn phiêu lưu ký", author: "Tô Hoài", category: "Văn học", price: 120000, color: "#6b5a2e", desc: "Tác phẩm thiếu nhi kinh điển của Tô Hoài." },
  { id: 6, title: "Truyện Kiều (bản chú giải)", author: "Nguyễn Du", category: "Văn học", price: 250000, color: "#7a5c3e", desc: "Bản chú giải đầy đủ, phù hợp học tập và sưu tầm." },
  { id: 7, title: "Tuổi thơ dữ dội", author: "Phùng Quán", category: "Văn học", price: 180000, color: "#2f5d50", desc: "Tiểu thuyết về tuổi thơ trong kháng chiến." },
  { id: 8, title: "Vang bóng một thời", author: "Nguyễn Tuân", category: "Văn học", price: 320000, color: "#8a3b2e", desc: "Tuyển tập truyện ngắn đặc sắc của Nguyễn Tuân." },
  { id: 9, title: "Nỗi buồn chiến tranh", author: "Bảo Ninh", category: "Lịch sử", price: 210000, color: "#3e4a6b", desc: "Tiểu thuyết nổi tiếng về chiến tranh và con người." },
  { id: 10, title: "Đất rừng phương Nam", author: "Đoàn Giỏi", category: "Văn học", price: 150000, color: "#6b5a2e", desc: "Câu chuyện phiêu lưu ở miền Tây Nam Bộ." }
];

var CATEGORY_LIST = ["Văn học", "Lịch sử", "Truyện tranh", "Sách hiếm", "Có chữ ký", "Ngoại văn"];
var COVER_COLORS = ["#7a5c3e", "#2f5d50", "#8a3b2e", "#3e4a6b", "#6b5a2e"];
var SHIPPING_FEE = 30000;
var FREE_SHIP_FROM = 500000;

// ---------- localStorage an toàn (có thể bị chặn ở chế độ riêng tư) ----------
function store(key, fallback) {
  try {
    var v = JSON.parse(localStorage.getItem(key));
    return v === null || v === undefined ? fallback : v;
  } catch (e) { return fallback; }
}
function save(key, value) {
  try { localStorage.setItem(key, JSON.stringify(value)); } catch (e) { /* bỏ qua */ }
}

// ---------- Sách: sách mẫu + sách người bán đã đăng ----------
// Sách người bán đăng nằm trong "gian hàng"; chỉ sách có onMarket = true mới hiện ở trang Sách và tìm kiếm.
function getPostedBooks() { return store("postedBooks", []); }
function getAllBooks() {
  return BASE_BOOKS.concat(getPostedBooks().filter(function (b) { return b.onMarket; }));
}
function getBook(id) {
  return getAllBooks().filter(function (b) { return b.id === id; })[0] || null;
}

// ---------- Tìm kiếm (bản JavaScript của search_books.py) ----------
function normalize(text) {
  return String(text || "")
    .replace(/đ/g, "d").replace(/Đ/g, "D")
    .normalize("NFD").replace(/[̀-ͯ]/g, "")
    .toLowerCase().trim();
}

// Tìm theo tên/tác giả (không phân biệt dấu), thể loại, khoảng giá.
// Sách "Liên hệ" (price = null) bị loại khi có lọc giá.
function searchBooks(opts) {
  opts = opts || {};
  var words = normalize(opts.keyword).split(/\s+/).filter(Boolean);
  var cat = normalize(opts.category);
  var min = opts.minPrice === undefined ? null : opts.minPrice;
  var max = opts.maxPrice === undefined ? null : opts.maxPrice;
  return getAllBooks().filter(function (book) {
    var hay = normalize(book.title + " " + book.author + " " + (book.tags || []).join(" "));
    if (!words.every(function (w) { return hay.indexOf(w) !== -1; })) return false;
    if (cat && cat !== normalize(book.category)) return false;
    if (min !== null && (book.price === null || book.price < min)) return false;
    if (max !== null && (book.price === null || book.price > max)) return false;
    return true;
  });
}

// ---------- Định dạng ----------
function formatPrice(price) {
  return price === null || price === undefined ? "Liên hệ" : price.toLocaleString("vi-VN") + " đ";
}
function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, function (c) {
    return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
  });
}

// ---------- Giỏ hàng: { "<id sách>": số lượng } ----------
function getCart() { return store("cart", {}); }
function cartCount() {
  var cart = getCart();
  return Object.keys(cart).reduce(function (s, k) { return s + cart[k]; }, 0);
}
function addToCart(id) {
  var book = getBook(id);
  if (!book || book.price === null) return false; // sách "Liên hệ" không cho mua
  var cart = getCart();
  cart[id] = Math.min((cart[id] || 0) + 1, 99);
  save("cart", cart);
  updateCartBadge();
  return true;
}
function setCartQty(id, qty) {
  var cart = getCart();
  if (qty <= 0) delete cart[id]; else cart[id] = Math.min(qty, 99);
  save("cart", cart);
  updateCartBadge();
}
function clearCart() { save("cart", {}); updateCartBadge(); }
function updateCartBadge() {
  var el = document.getElementById("cart");
  if (el) el.textContent = cartCount();
}

// Thẻ sách dùng chung cho các danh sách
function bookCardHtml(b, withButton) {
  var btn = "";
  if (withButton) {
    btn = b.price === null
      ? '<button class="btn-small" disabled>Liên hệ để mua</button>'
      : '<button class="btn-small" data-add="' + b.id + '">Thêm vào giỏ</button>';
  }
  return '<div class="book"><div class="cover" style="background:' + escapeHtml(b.color) + '">' +
    escapeHtml(b.title) + '</div><h4>' + escapeHtml(b.title) + ' - ' + escapeHtml(b.author) +
    '</h4><div class="price">' + formatPrice(b.price) + '</div>' + btn + '</div>';
}
