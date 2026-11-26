/* Chức năng tìm kiếm sách (bản JavaScript của search_books.py).
 * Trang web tĩnh không chạy được Python, nên logic được viết lại bằng JS.
 * Tìm theo tên/tác giả (không phân biệt dấu), thể loại và khoảng giá.
 */

// Dữ liệu mẫu, khớp với các sách hiển thị trên trang chủ. price = null nghĩa là "Liên hệ".
const BOOKS = [
  { id: 1, title: "Truyện Kiều (bản chú giải)", author: "Nguyễn Du", category: "Văn học", price: 250000, color: "#7a5c3e" },
  { id: 2, title: "Tuổi thơ dữ dội", author: "Phùng Quán", category: "Văn học", price: 180000, color: "#2f5d50" },
  { id: 3, title: "Vang bóng một thời", author: "Nguyễn Tuân", category: "Văn học", price: 320000, color: "#8a3b2e" },
  { id: 4, title: "Nỗi buồn chiến tranh", author: "Bảo Ninh", category: "Văn học", price: 210000, color: "#3e4a6b" },
  { id: 5, title: "Đất rừng phương Nam", author: "Đoàn Giỏi", category: "Văn học", price: 150000, color: "#6b5a2e" },
  { id: 6, title: "Âm thanh và cuồng nộ", author: "William Faulkner", category: "Ngoại văn", price: 1500000, color: "#7a5c3e" },
  { id: 7, title: "Tình cao thượng (bản đặc biệt)", author: "Nguyễn Mạnh Côn", category: "Sách hiếm", price: null, color: "#2f5d50" },
  { id: 8, title: "Combo truyện tranh 70 tập", author: "Nhiều tác giả", category: "Truyện tranh", price: 1050000, color: "#8a3b2e" },
  { id: 9, title: "Số đỏ (bản in 1936)", author: "Vũ Trọng Phụng", category: "Sách hiếm", price: 850000, color: "#3e4a6b" },
  { id: 10, title: "Dế mèn phiêu lưu ký", author: "Tô Hoài", category: "Văn học", price: 120000, color: "#6b5a2e" },
];

// Chuyển về chữ thường, bỏ dấu tiếng Việt.
function normalize(text) {
  return String(text || "")
    .replace(/đ/g, "d")
    .replace(/Đ/g, "D")
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .toLowerCase()
    .trim();
}

// Tìm sách theo từ khóa, thể loại, khoảng giá. Sách "Liên hệ" (price = null) bị loại khi lọc theo giá.
function searchBooks({ keyword = "", category = "", minPrice = null, maxPrice = null } = {}) {
  const words = normalize(keyword).split(/\s+/).filter(Boolean);
  const cat = normalize(category);
  return BOOKS.filter((book) => {
    const haystack = normalize(book.title + " " + book.author);
    if (!words.every((w) => haystack.includes(w))) return false;
    if (cat && cat !== normalize(book.category)) return false;
    if (minPrice !== null && (book.price === null || book.price < minPrice)) return false;
    if (maxPrice !== null && (book.price === null || book.price > maxPrice)) return false;
    return true;
  });
}

function formatPrice(price) {
  return price === null ? "Liên hệ" : price.toLocaleString("vi-VN") + " đ";
}

function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("search-form");
  const input = document.getElementById("search-input");
  const box = document.getElementById("search-results");
  const grid = document.getElementById("search-grid");
  const info = document.getElementById("search-info");
  const priceSel = document.getElementById("search-price");
  const clearBtn = document.getElementById("search-clear");
  if (!form || !input || !box) return;

  let currentCategory = "";

  function priceRange() {
    const [min, max] = priceSel.value.split("-");
    return { minPrice: min ? Number(min) : null, maxPrice: max ? Number(max) : null };
  }

  function render() {
    const results = searchBooks({ keyword: input.value, category: currentCategory, ...priceRange() });
    const parts = [];
    if (input.value.trim()) parts.push(`từ khóa "${escapeHtml(input.value.trim())}"`);
    if (currentCategory) parts.push(`thể loại "${escapeHtml(currentCategory)}"`);
    info.innerHTML = `Tìm thấy <b>${results.length}</b> sách` + (parts.length ? " cho " + parts.join(", ") : "");
    grid.innerHTML = results.length
      ? results
          .map(
            (b) => `<div class="book">
              <div class="cover" style="background:${b.color}">${escapeHtml(b.title)}</div>
              <h4>${escapeHtml(b.title)} - ${escapeHtml(b.author)}</h4>
              <div class="price">${formatPrice(b.price)}</div>
            </div>`
          )
          .join("")
      : '<p class="search-empty">Không tìm thấy sách phù hợp.</p>';
    box.hidden = false;
  }

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    currentCategory = "";
    render();
    box.scrollIntoView({ behavior: "smooth", block: "start" });
  });

  priceSel.addEventListener("change", render);

  clearBtn.addEventListener("click", () => {
    input.value = "";
    currentCategory = "";
    priceSel.value = "";
    box.hidden = true;
  });

  // Bấm vào ô danh mục nổi bật để lọc theo thể loại.
  document.querySelectorAll(".cats .cat").forEach((el) => {
    el.addEventListener("click", (e) => {
      e.preventDefault();
      currentCategory = el.lastChild.textContent.trim();
      input.value = "";
      render();
      box.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });
});
