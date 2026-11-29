/* Trang Đăng bán: kiểm tra thông tin sách (giống bookstore/verifier.py), gian hàng, đưa lên/gỡ khỏi chợ. */
(function () {
  var MIN_PRICE = 1000, MAX_PRICE = 10000000, MAX_NAME = 200, MAX_DESC = 2000, MAX_TAGS = 10, MAX_TAG_LEN = 30;
  var rows = document.getElementById("stall-rows");

  function parseTags(raw) {
    var seen = [];
    String(raw || "").split(",").forEach(function (t) {
      t = t.trim().replace(/\s+/g, " ").toLowerCase();
      if (t && seen.indexOf(t) === -1) seen.push(t);
    });
    return seen;
  }
  function parsePrice(raw) {
    var s = String(raw || "").trim().replace(/[.,\s]/g, "");
    return /^\d+$/.test(s) ? parseInt(s, 10) : null;
  }

  function verify(name, desc, price, tags) {
    var errors = [];
    name = name.trim().replace(/\s+/g, " ");
    var p = parsePrice(price);
    var tagList = parseTags(tags);
    if (!name) errors.push("Vui lòng nhập tên sách.");
    else if (name.length > MAX_NAME) errors.push("Tên sách tối đa " + MAX_NAME + " ký tự.");
    if (desc.length > MAX_DESC) errors.push("Mô tả tối đa " + MAX_DESC + " ký tự.");
    if (p === null) errors.push("Giá phải là số nguyên (VND).");
    else if (p < MIN_PRICE || p > MAX_PRICE) errors.push("Giá phải từ 1.000 đến 10.000.000 VND.");
    if (tagList.length === 0) errors.push("Sách phải có ít nhất 1 thẻ.");
    else if (tagList.length > MAX_TAGS) errors.push("Sách có tối đa " + MAX_TAGS + " thẻ.");
    else if (tagList.some(function (t) { return t.length > MAX_TAG_LEN; })) errors.push("Mỗi thẻ tối đa " + MAX_TAG_LEN + " ký tự.");
    return { errors: errors, name: name, price: p, tags: tagList };
  }

  function renderStall() {
    var list = getPostedBooks();
    document.getElementById("stall-empty").hidden = list.length > 0;
    document.getElementById("stall-table").hidden = list.length === 0;
    rows.innerHTML = list.map(function (b) {
      return "<tr><td>" + escapeHtml(b.title) + "<br><small>" + escapeHtml(b.author) + " · " + escapeHtml(b.category) + "</small></td>" +
        "<td>" + formatPrice(b.price) + "</td><td>" + escapeHtml((b.tags || []).join(", ")) + "</td>" +
        "<td>" + (b.onMarket ? "Đang bán trên chợ" : "Trong gian hàng") + "</td>" +
        '<td><button class="btn-small" data-toggle="' + b.id + '">' + (b.onMarket ? "Gỡ khỏi chợ" : "Đưa lên chợ") + "</button> " +
        '<button class="btn-small" data-remove="' + b.id + '">Xóa</button></td></tr>';
    }).join("");
  }

  document.getElementById("sell-form").addEventListener("submit", function (e) {
    e.preventDefault();
    var v = verify(
      document.getElementById("s-name").value,
      document.getElementById("s-desc").value.trim(),
      document.getElementById("s-price").value,
      document.getElementById("s-tags").value
    );
    var box = document.getElementById("s-errors");
    box.hidden = v.errors.length === 0;
    box.innerHTML = v.errors.map(function (m) { return "<li>" + m + "</li>"; }).join("");
    if (v.errors.length) return;

    var list = getPostedBooks();
    var nextId = list.reduce(function (m, b) { return Math.max(m, b.id); }, 1000) + 1; // id sách đăng bắt đầu từ 1001
    list.push({
      id: nextId, title: v.name,
      author: document.getElementById("s-author").value.trim() || "Không rõ",
      category: document.getElementById("s-category").value,
      price: v.price, tags: v.tags,
      desc: document.getElementById("s-desc").value.trim(),
      color: COVER_COLORS[nextId % COVER_COLORS.length],
      onMarket: document.getElementById("s-publish").checked
    });
    save("postedBooks", list);
    this.reset();
    renderStall();
  });

  rows.addEventListener("click", function (e) {
    var list = getPostedBooks(), id;
    if ((id = e.target.getAttribute("data-toggle"))) {
      list.forEach(function (b) { if (b.id === Number(id)) b.onMarket = !b.onMarket; });
    } else if ((id = e.target.getAttribute("data-remove"))) {
      list = list.filter(function (b) { return b.id !== Number(id); });
    } else return;
    save("postedBooks", list);
    renderStall();
  });

  renderStall();
})();
