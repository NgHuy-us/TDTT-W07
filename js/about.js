/* Trang Giới thiệu & Liên hệ: kiểm tra form liên hệ (demo, không gửi đi đâu). */
document.getElementById("contact-form").addEventListener("submit", function (e) {
  e.preventDefault();
  var name = document.getElementById("m-name").value.trim();
  var email = document.getElementById("m-email").value.trim();
  var msg = document.getElementById("m-msg").value.trim();
  var errors = [];
  if (name.length < 2) errors.push("Vui lòng nhập họ tên.");
  if (!/^\S+@\S+\.\S+$/.test(email)) errors.push("Email chưa hợp lệ.");
  if (msg.length < 5) errors.push("Vui lòng nhập nội dung.");
  var box = document.getElementById("m-errors");
  box.hidden = errors.length === 0;
  box.innerHTML = errors.map(function (m) { return "<li>" + m + "</li>"; }).join("");
  document.getElementById("m-ok").hidden = errors.length > 0;
  if (!errors.length) this.reset();
});
