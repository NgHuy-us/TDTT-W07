/* Trang Giỏ hàng: cập nhật số lượng, xóa, tính tiền + phí giao, thanh toán. */
(function () {
  var rows = document.getElementById("cart-rows");

  function lines() {
    var cart = getCart();
    var out = [];
    Object.keys(cart).forEach(function (id) {
      var b = getBook(Number(id));
      if (b && b.price !== null) out.push({ book: b, qty: cart[id] });
    });
    return out;
  }

  function totals(list) {
    var sub = list.reduce(function (s, l) { return s + l.book.price * l.qty; }, 0);
    var ship = sub === 0 || sub >= FREE_SHIP_FROM ? 0 : SHIPPING_FEE;
    return { sub: sub, ship: ship, total: sub + ship };
  }

  function render() {
    var list = lines();
    document.getElementById("cart-empty").hidden = list.length > 0;
    document.getElementById("cart-content").hidden = list.length === 0;
    rows.innerHTML = list.map(function (l) {
      return "<tr><td>" + escapeHtml(l.book.title) + "<br><small>" + escapeHtml(l.book.author) + "</small></td>" +
        "<td>" + formatPrice(l.book.price) + "</td>" +
        '<td><button class="qty" data-dec="' + l.book.id + '" aria-label="Giảm">−</button> ' +
        "<b>" + l.qty + '</b> <button class="qty" data-inc="' + l.book.id + '" aria-label="Tăng">+</button></td>' +
        "<td>" + formatPrice(l.book.price * l.qty) + "</td>" +
        '<td><button class="btn-small" data-del="' + l.book.id + '">Xóa</button></td></tr>';
    }).join("");
    var t = totals(list);
    document.getElementById("t-sub").textContent = formatPrice(t.sub);
    document.getElementById("t-ship").textContent = t.ship ? formatPrice(t.ship) : "Miễn phí";
    document.getElementById("t-total").textContent = formatPrice(t.total);
    updateCartBadge();
  }

  rows.addEventListener("click", function (e) {
    var t = e.target, cart = getCart(), id;
    if ((id = t.getAttribute("data-inc"))) setCartQty(Number(id), (cart[id] || 0) + 1);
    else if ((id = t.getAttribute("data-dec"))) setCartQty(Number(id), (cart[id] || 0) - 1);
    else if ((id = t.getAttribute("data-del"))) setCartQty(Number(id), 0);
    else return;
    render();
  });

  document.getElementById("checkout-form").addEventListener("submit", function (e) {
    e.preventDefault();
    var list = lines();
    var name = document.getElementById("c-name").value.trim();
    var phone = document.getElementById("c-phone").value.replace(/[\s.]/g, "");
    var address = document.getElementById("c-address").value.trim();
    var pay = document.querySelector('input[name="pay"]:checked').value;
    var errors = [];
    if (list.length === 0) errors.push("Giỏ hàng đang trống.");
    if (name.length < 2) errors.push("Vui lòng nhập họ tên.");
    if (!/^0\d{9}$/.test(phone)) errors.push("Số điện thoại phải gồm 10 số và bắt đầu bằng 0.");
    if (address.length < 5) errors.push("Vui lòng nhập địa chỉ nhận hàng.");
    var box = document.getElementById("c-errors");
    box.hidden = errors.length === 0;
    box.innerHTML = errors.map(function (m) { return "<li>" + m + "</li>"; }).join("");
    if (errors.length) return;

    var t = totals(list);
    var code = "DH" + Date.now().toString().slice(-8);
    var orders = store("orders", []);
    orders.push({
      code: code, name: name, phone: phone, address: address,
      note: document.getElementById("c-note").value.trim(), pay: pay,
      items: list.map(function (l) { return { id: l.book.id, title: l.book.title, qty: l.qty, price: l.book.price }; }),
      total: t.total, date: new Date().toLocaleString("vi-VN")
    });
    save("orders", orders);
    clearCart();
    document.getElementById("cart-view").hidden = true;
    document.getElementById("order-done").hidden = false;
    document.getElementById("o-code").textContent = code;
    document.getElementById("o-summary").textContent =
      "Tổng thanh toán " + formatPrice(t.total) + " (" + pay + "). Giao đến: " + address + ".";
    window.scrollTo(0, 0);
  });

  render();
})();
