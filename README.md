# Book posting page

Part of the book selling website: lets a seller post books to their stall
and send them to the market. Home and Search pages are placeholders.

## Flow (from `Book_posting_page.drawio`)
User → Book selling page → **Security** (asks for password, stored hashed)
→ **Seller stall** → post book (name, description, price, tags)
→ **Verifier** (valid name? valid price? ≥1 tag?) → stall
→ "Add to market" → shown on the Searching page.

## Rules
- Each seller has exactly one stall (`stall.seller_id` is UNIQUE).
- Every book has at least 1 tag.
- Price must be a whole number from 1,000 to 10,000,000 VND.
- Cover image (optional) must pass the Image Verifier: JPG/PNG/WEBP, ≤ 5 MB,
  200–6000 px, and no sensitive (nude) content — checked offline with NudeNet.
  If the detector can't run, the upload is rejected (fail closed).

## Run
```bash
pip install -r requirements.txt
python run.py          # http://127.0.0.1:5000/sell/
python -m pytest       # run tests
```

## Structure
| File | Role |
|---|---|
| `bookstore/security.py` | register / login, password hashing, `login_required` |
| `bookstore/stall.py` | seller stall, post book, add/remove from market |
| `bookstore/verifier.py` | book validation rules |
| `bookstore/image_verifier.py` | cover image checks, sensitive-content filter |
| `bookstore/books.py` | book storage queries |
| `bookstore/pages.py` | placeholder Home & Search pages |
