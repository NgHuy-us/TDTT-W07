"""Book repository: stall inventory and market listing."""
from .db import get_db


def add_book(stall_id, book, image=None):
    db = get_db()
    cur = db.execute(
        "INSERT INTO book (stall_id, name, description, price, image) VALUES (?, ?, ?, ?, ?)",
        (stall_id, book.name, book.description, book.price, image))
    db.executemany("INSERT INTO book_tag (book_id, tag) VALUES (?, ?)",
                   [(cur.lastrowid, t) for t in book.tags])
    db.commit()
    return cur.lastrowid


def _with_tags(rows):
    db = get_db()
    out = []
    for r in rows:
        d = dict(r)
        d["tags"] = [t["tag"] for t in db.execute(
            "SELECT tag FROM book_tag WHERE book_id = ? ORDER BY rowid", (r["id"],))]
        out.append(d)
    return out


def books_in_stall(stall_id):
    return _with_tags(get_db().execute(
        "SELECT * FROM book WHERE stall_id = ? ORDER BY id DESC", (stall_id,)))


def market_books():
    return _with_tags(get_db().execute(
        "SELECT b.*, s.name AS stall_name FROM book b JOIN stall s ON s.id = b.stall_id "
        "WHERE b.on_market = 1 ORDER BY b.id DESC"))


def set_on_market(stall_id, book_id, value):
    """Only the owner's stall can change its books. Returns True if updated."""
    db = get_db()
    cur = db.execute("UPDATE book SET on_market = ? WHERE id = ? AND stall_id = ?",
                     (1 if value else 0, book_id, stall_id))
    db.commit()
    return cur.rowcount == 1
