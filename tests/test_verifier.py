import pytest
from bookstore.verifier import parse_tags, verify_book


def test_valid_book():
    book, errs = verify_book("  Dế Mèn   phiêu lưu ký ", "Classic", "85.000", "Novel, kids,novel")
    assert errs == []
    assert book.name == "Dế Mèn phiêu lưu ký" and book.price == 85000
    assert book.tags == ["novel", "kids"]


@pytest.mark.parametrize("price", ["1000000000", "999", "0", "-5", "abc", "", "12.5e3"])
def test_invalid_prices(price):
    book, errs = verify_book("Book", "", price, "x")
    assert book is None and any("Giá" in e for e in errs)


@pytest.mark.parametrize("price", ["1000", "10000000"])
def test_price_bounds_inclusive(price):
    assert verify_book("Book", "", price, "x")[1] == []


@pytest.mark.parametrize("tags", ["", " , ,", None])
def test_needs_at_least_one_tag(tags):
    book, errs = verify_book("Book", "", "50000", tags)
    assert "Sách phải có ít nhất 1 thẻ." in errs


def test_name_required():
    assert "Vui lòng nhập tên sách." in verify_book("   ", "", "50000", "a")[1]


def test_parse_tags_dedupes():
    assert parse_tags("A, a ,  b  c ") == ["a", "b c"]
