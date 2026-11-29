// Dữ liệu mẫu cho từng cuộc trò chuyện (chỉ giả lập, không có server)
var conversations = {
  minh: {
    title: "Minh (người bán)",
    book: "Harry Potter tập 1 - 45.000đ",
    messages: [
      { from: "them", text: "Chào bạn, cuốn Harry Potter này còn không?" },
      { from: "me", text: "Còn nhé, sách còn khá mới, bìa hơi cũ." },
      { from: "them", text: "Bạn có thể bớt giá được không?" }
    ]
  },
  lan: {
    title: "Lan (người mua)",
    book: "Giáo trình Giải tích 1 - 30.000đ",
    messages: [
      { from: "them", text: "Mình muốn mua giáo trình Giải tích 1." },
      { from: "me", text: "Ok bạn, mình có thể giao ở cổng trường." }
    ]
  }
};

// Nếu đã có tin nhắn lưu trong trình duyệt thì dùng lại (để tải lại trang không mất tin)
try {
  var saved = JSON.parse(localStorage.getItem("chatConversations"));
  if (saved && saved.minh && saved.lan) conversations = saved;
} catch (e) { /* bỏ qua */ }

function saveConversations() {
  try { localStorage.setItem("chatConversations", JSON.stringify(conversations)); } catch (e) { /* bỏ qua */ }
}

var current = "minh";
var messagesBox = document.getElementById("messages");
var input = document.getElementById("msg-input");

// Hiển thị toàn bộ tin nhắn của cuộc trò chuyện đang chọn
function render() {
  var conv = conversations[current];
  document.getElementById("chat-title").textContent = conv.title;
  document.getElementById("chat-book").textContent = conv.book;
  messagesBox.innerHTML = "";
  conv.messages.forEach(function (m) {
    var div = document.createElement("div");
    div.className = "msg " + m.from;
    div.textContent = m.text;
    messagesBox.appendChild(div);
  });
  messagesBox.scrollTop = messagesBox.scrollHeight;
}

// Gửi tin nhắn mới
function sendMessage() {
  var text = input.value.trim();
  if (text === "") return;
  conversations[current].messages.push({ from: "me", text: text });
  saveConversations();
  input.value = "";
  render();
}

document.getElementById("send-btn").addEventListener("click", sendMessage);
input.addEventListener("keydown", function (e) {
  if (e.key === "Enter") sendMessage();
});

// Chuyển cuộc trò chuyện
document.querySelectorAll(".conv").forEach(function (btn) {
  btn.addEventListener("click", function () {
    document.querySelectorAll(".conv").forEach(function (b) { b.classList.remove("active"); });
    btn.classList.add("active");
    current = btn.getAttribute("data-id");
    render();
  });
});

render();
