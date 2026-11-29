/* Trang Sách: danh sách, tìm kiếm, lọc thể loại/giá, sắp xếp, xem chi tiết, thêm vào giỏ. */
(function () {
  var kw = document.getElementById("f-keyword");
  var cat = document.getElementById("f-category");
  var price = document.getElementById("f-price");
  var sort = document.getElementById("f-sort");
  var grid = document.getElementById("book-grid");
  var info = document.getElementById("book-info");
  var dlg = document.getElementById("book-dialog");
  var current = null;

  // Đọc ?q=...&cat=... từ thanh tìm kiếm ở header hoặc từ liên kết khác
  var params = new URLSearchParams(location.search);
  kw.value = params.get("q") || "";
  cat.value = params.get("cat") || "";

  function render() {
    var parts = price.value.split("-");
    var list = searchBooks({
      keyword: kw.value,
      category: cat.value,
      minPrice: parts[0] ? Number(parts[0]) : null,
      maxPrice: parts[1] ? Number(parts[1]) : null
    });
    if (sort.value) {
      // Sách "Liên hệ" (không có giá) luôn xếp cuối
      list = list.slice().sort(function (a, b) {
        if (a.price === null) return 1;
        if (b.price === null) return -1;
        return sort.value === "asc" ? a.price - b.price : b.price - a.price;
      });
    }
    info.textContent = "Tìm thấy " + list.length + " sách";
    grid.innerHTML = list.length
      ? list.map(function (b) {
          return '<div class="book-wrap" data-open="' + b.id + '">' + bookCardHtml(b, true) + "</div>";
        }).join("")
      : '<p class="search-empty">Không tìm thấy sách phù hợp.</p>';
  }

  function openDetail(id) {
    var b = getBook(id);
    if (!b) return;
    current = b;
    document.getElementById("d-title").textContent = b.title;
    document.getElementById("d-meta").textContent = b.author + " · " + b.category;
    document.getElementById("d-desc").textContent = b.desc || "Chưa có mô tả.";
    document.getElementById("d-price").textContent = formatPrice(b.price);
    var canBuy = b.price !== null;
    document.getElementById("d-add").disabled = !canBuy;
    document.getElementById("d-buy").disabled = !canBuy;
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
  }

  grid.addEventListener("click", function (e) {
    var addId = e.target.getAttribute("data-add");
    if (addId) {
      if (addToCart(Number(addId))) {
        e.target.textContent = "Đã thêm ✓";
        setTimeout(function () { e.target.textContent = "Thêm vào giỏ"; }, 1200);
      }
      return;
    }
    var wrap = e.target.closest("[data-open]");
    if (wrap && e.target.tagName !== "BUTTON") openDetail(Number(wrap.getAttribute("data-open")));
  });

  document.getElementById("d-add").addEventListener("click", function () {
    if (current && addToCart(current.id)) {
      this.textContent = "Đã thêm ✓";
      var self = this;
      setTimeout(function () { self.textContent = "Thêm vào giỏ"; }, 1200);
    }
  });
  document.getElementById("d-buy").addEventListener("click", function () {
    if (current && addToCart(current.id)) location.href = "cart.html";
  });
  document.getElementById("d-close").addEventListener("click", function () {
    if (dlg.close) dlg.close(); else dlg.removeAttribute("open");
  });

  [kw, cat, price, sort].forEach(function (el) {
    el.addEventListener(el === kw ? "input" : "change", render);
  });
  document.getElementById("f-reset").addEventListener("click", function () {
    kw.value = ""; cat.value = ""; price.value = ""; sort.value = "";
    render();
  });

  render();
})();
