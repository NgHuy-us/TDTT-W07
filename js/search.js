/* Tìm kiếm ngay trên trang chủ (bản JavaScript của search_books.py).
 * Dữ liệu và hàm searchBooks, formatPrice, escapeHtml nằm trong js/data.js,
 * nên trang nào dùng file này phải nạp data.js trước.
 */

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
      ? results.map((b) => bookCardHtml(b, true)).join("")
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

  // Nút "Thêm vào giỏ" trong kết quả tìm kiếm
  grid.addEventListener("click", (e) => {
    const id = e.target.getAttribute && e.target.getAttribute("data-add");
    if (id && addToCart(Number(id))) {
      e.target.textContent = "Đã thêm ✓";
      setTimeout(() => { e.target.textContent = "Thêm vào giỏ"; }, 1200);
    }
  });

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
