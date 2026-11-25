"""Verifier: validates book information before it enters a stall.

Diagram: "verify book information : valid name ? valid price ?"
"""
from dataclasses import dataclass, field

MIN_PRICE = 1_000          # VND
MAX_PRICE = 10_000_000     # VND - e.g. a book cannot cost 1 billion VND
MAX_NAME_LEN = 200
MAX_DESC_LEN = 2_000
MAX_TAGS = 10
MAX_TAG_LEN = 30


@dataclass
class BookInput:
    name: str
    description: str
    price: int
    tags: list = field(default_factory=list)


def parse_tags(raw):
    """'Novel, fantasy ,novel' -> ['novel', 'fantasy'] (lowercase, unique, ordered)."""
    seen = []
    for t in (raw or "").split(","):
        t = " ".join(t.split()).lower()
        if t and t not in seen:
            seen.append(t)
    return seen


def parse_price(raw):
    """Accept '120000', '120.000', '120,000'. Returns int or None."""
    s = str(raw or "").strip().replace(".", "").replace(",", "").replace(" ", "")
    return int(s) if s.isdigit() else None


def verify_book(name, description, price, tags):
    """Return (BookInput, []) when valid, otherwise (None, [error messages])."""
    errors = []
    name = " ".join((name or "").split())
    description = (description or "").strip()
    price_val = parse_price(price)
    tag_list = parse_tags(tags) if isinstance(tags, str) else parse_tags(",".join(tags or []))

    if not name:
        errors.append("Vui lòng nhập tên sách.")
    elif len(name) > MAX_NAME_LEN:
        errors.append(f"Tên sách tối đa {MAX_NAME_LEN} ký tự.")

    if len(description) > MAX_DESC_LEN:
        errors.append(f"Mô tả tối đa {MAX_DESC_LEN} ký tự.")

    if price_val is None:
        errors.append("Giá phải là số nguyên (VND).")
    elif not MIN_PRICE <= price_val <= MAX_PRICE:
        errors.append(f"Giá phải từ {MIN_PRICE:,} đến {MAX_PRICE:,} VND.")

    if not tag_list:
        errors.append("Sách phải có ít nhất 1 thẻ.")
    elif len(tag_list) > MAX_TAGS:
        errors.append(f"Sách có tối đa {MAX_TAGS} thẻ.")
    elif any(len(t) > MAX_TAG_LEN for t in tag_list):
        errors.append(f"Mỗi thẻ tối đa {MAX_TAG_LEN} ký tự.")

    if errors:
        return None, errors
    return BookInput(name, description, price_val, tag_list), []
