"""Seller stall (protected by Security): post books and send them to market."""
import os
import uuid

from flask import (Blueprint, abort, current_app, flash, g, redirect,
                   render_template, request, url_for)

from . import books
from .security import login_required
from .image_verifier import MAX_IMAGE_BYTES, verify_image
from .verifier import MAX_PRICE, MIN_PRICE, verify_book

bp = Blueprint("stall", __name__, url_prefix="/stall")


@bp.route("/")
@login_required
def view():
    return render_template("stall/view.html", stall=g.stall,
                           books=books.books_in_stall(g.stall["id"]))


@bp.route("/new", methods=("GET", "POST"))
@login_required
def new_book():
    form = {}
    if request.method == "POST":
        form = request.form
        book, errors = verify_book(form.get("name"), form.get("description"),
                                   form.get("price"), form.get("tags"))
        image_bytes, img_errors = verify_image(request.files.get("image"))
        errors += img_errors
        if errors:
            for e in errors:
                flash(e, "error")
        else:
            image_name = None
            if image_bytes:
                image_name = f"{uuid.uuid4().hex}.jpg"   # never trust the user's file name
                with open(os.path.join(current_app.config["UPLOAD_FOLDER"], image_name), "wb") as f:
                    f.write(image_bytes)
            book_id = books.add_book(g.stall["id"], book, image_name)
            if form.get("publish"):
                books.set_on_market(g.stall["id"], book_id, True)
            flash(f"Đã thêm '{book.name}' vào gian hàng.", "success")
            return redirect(url_for("stall.view"))
    return render_template("stall/new_book.html", form=form, min_price=MIN_PRICE,
                           max_price=MAX_PRICE, max_image_mb=MAX_IMAGE_BYTES // (1024 * 1024))


@bp.app_errorhandler(413)
def too_large(_):
    flash("Ảnh quá lớn.", "error")
    return redirect(url_for("stall.new_book"))


@bp.route("/<int:book_id>/market", methods=("POST",))
@login_required
def toggle_market(book_id):
    publish = request.form.get("action") == "publish"
    if not books.set_on_market(g.stall["id"], book_id, publish):
        abort(404)
    flash("Sách đã được đưa lên chợ." if publish else "Đã gỡ sách khỏi chợ.",
          "success")
    return redirect(url_for("stall.view"))
