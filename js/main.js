// Bật/tắt menu trên điện thoại khi bấm nút ☰
var menuToggle = document.getElementById('menu-toggle');
if (menuToggle) {
  menuToggle.addEventListener('click', function () {
    document.getElementById('menu').classList.toggle('open');
  });
}

// Hiện số lượng sách trong giỏ hàng trên biểu tượng 🛍️ (cần js/data.js)
if (typeof updateCartBadge === 'function') {
  updateCartBadge();
}
