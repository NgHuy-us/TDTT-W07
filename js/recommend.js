// Dữ liệu đánh giá lưu trong localStorage của trình duyệt
var KEY = 'bookReviews';

function loadReviews() {
  try {
    return JSON.parse(localStorage.getItem(KEY)) || [];
  } catch (e) {
    return [];
  }
}

function saveReviews(list) {
  localStorage.setItem(KEY, JSON.stringify(list));
}

function starText(n) {
  return '★'.repeat(n) + '☆'.repeat(5 - n);
}

// Cập nhật điểm trung bình dưới mỗi cuốn sách
function renderRatings() {
  var list = loadReviews();
  document.querySelectorAll('[data-rating-for]').forEach(function (el) {
    var id = el.getAttribute('data-rating-for');
    var items = list.filter(function (r) { return r.bookId === id; });
    if (items.length === 0) {
      el.textContent = 'Chưa có đánh giá';
      return;
    }
    var sum = items.reduce(function (s, r) { return s + r.stars; }, 0);
    var avg = sum / items.length;
    el.textContent = starText(Math.round(avg)) + ' ' + avg.toFixed(1) +
      ' (' + items.length + ' đánh giá)';
  });
}

// Hiện danh sách đánh giá của cuốn sách đang chọn
function renderList() {
  var box = document.getElementById('review-list');
  var bookId = document.getElementById('review-book').value;
  var items = loadReviews().filter(function (r) { return r.bookId === bookId; });
  box.textContent = '';

  if (items.length === 0) {
    var empty = document.createElement('p');
    empty.textContent = 'Cuốn sách này chưa có đánh giá nào. Hãy là người đầu tiên!';
    box.appendChild(empty);
    return;
  }

  items.slice().reverse().forEach(function (r) {
    var div = document.createElement('div');
    div.className = 'review-item';

    var head = document.createElement('strong');
    head.textContent = r.name + '  ' + starText(r.stars);

    var text = document.createElement('p');
    text.textContent = r.comment;

    var date = document.createElement('small');
    date.textContent = r.date;

    div.appendChild(head);
    div.appendChild(text);
    div.appendChild(date);
    box.appendChild(div);
  });
}

document.getElementById('review-form').addEventListener('submit', function (e) {
  e.preventDefault();

  var name = document.getElementById('review-name').value.trim();
  var comment = document.getElementById('review-comment').value.trim();
  if (name === '' || comment === '') {
    alert('Vui lòng nhập tên và nhận xét.');
    return;
  }

  var list = loadReviews();
  list.push({
    bookId: document.getElementById('review-book').value,
    name: name,
    stars: parseInt(document.getElementById('review-stars').value, 10),
    comment: comment,
    date: new Date().toLocaleDateString('vi-VN')
  });
  saveReviews(list);

  document.getElementById('review-name').value = '';
  document.getElementById('review-comment').value = '';
  renderRatings();
  renderList();
});

document.getElementById('review-book').addEventListener('change', renderList);

renderRatings();
renderList();