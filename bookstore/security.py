"""Security module: guards access to a seller's stall.

Diagram flow: User -> "Access user book stall" -> Security asks password
-> user sends password (encoded/hashed) -> access allowed if password right.
"""
import functools
import sqlite3

from flask import (Blueprint, flash, g, redirect, render_template, request,
                   session, url_for)
from werkzeug.security import check_password_hash, generate_password_hash

from .db import get_db

bp = Blueprint("security", __name__, url_prefix="/security")

MIN_PASSWORD_LEN = 6


def create_seller(username, password, stall_name):
    """Create a seller and his single stall. Returns (seller_id, error)."""
    username = (username or "").strip()
    stall_name = (stall_name or "").strip()
    if not username:
        return None, "Vui lòng nhập tên đăng nhập."
    if len(password or "") < MIN_PASSWORD_LEN:
        return None, f"Mật khẩu phải có ít nhất {MIN_PASSWORD_LEN} ký tự."
    if not stall_name:
        return None, "Vui lòng nhập tên gian hàng."
    db = get_db()
    try:
        cur = db.execute(
            "INSERT INTO seller (username, password_hash) VALUES (?, ?)",
            (username, generate_password_hash(password)),  # never store plain text
        )
        db.execute("INSERT INTO stall (seller_id, name) VALUES (?, ?)",
                   (cur.lastrowid, stall_name))
        db.commit()
    except sqlite3.IntegrityError:
        db.rollback()
        return None, f"Tài khoản '{username}' đã tồn tại."
    return cur.lastrowid, None


def verify_credentials(username, password):
    row = get_db().execute("SELECT * FROM seller WHERE username = ?",
                           ((username or "").strip(),)).fetchone()
    if row and check_password_hash(row["password_hash"], password or ""):
        return row
    return None


def get_stall_of(seller_id):
    return get_db().execute("SELECT * FROM stall WHERE seller_id = ?",
                            (seller_id,)).fetchone()


@bp.before_app_request
def load_logged_in_seller():
    sid = session.get("seller_id")
    g.seller = None
    g.stall = None
    if sid is not None:
        g.seller = get_db().execute("SELECT * FROM seller WHERE id = ?", (sid,)).fetchone()
        if g.seller:
            g.stall = get_stall_of(sid)


def login_required(view):
    @functools.wraps(view)
    def wrapped(**kwargs):
        if g.seller is None:
            flash("Vui lòng nhập mật khẩu để vào gian hàng.", "error")
            return redirect(url_for("security.login", next=request.path))
        return view(**kwargs)
    return wrapped


@bp.route("/register", methods=("GET", "POST"))
def register():
    if request.method == "POST":
        sid, err = create_seller(request.form.get("username"),
                                 request.form.get("password"),
                                 request.form.get("stall_name"))
        if err:
            flash(err, "error")
        else:
            session.clear()
            session["seller_id"] = sid
            flash("Đã tạo gian hàng của bạn.", "success")
            return redirect(url_for("selling.index"))
    return render_template("security/register.html")


@bp.route("/login", methods=("GET", "POST"))
def login():
    if request.method == "POST":
        seller = verify_credentials(request.form.get("username"),
                                    request.form.get("password"))
        if seller is None:
            flash("Sai tên đăng nhập hoặc mật khẩu.", "error")
        else:
            session.clear()
            session["seller_id"] = seller["id"]
            nxt = request.args.get("next", "")
            # only allow local redirects
            if not nxt.startswith("/") or nxt.startswith("//"):
                nxt = url_for("selling.index")
            return redirect(nxt)
    return render_template("security/login.html")


@bp.route("/logout", methods=("POST",))
def logout():
    session.clear()
    return redirect(url_for("pages.home"))
