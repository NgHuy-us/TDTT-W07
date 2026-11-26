"""Placeholder pages owned by other team members (Home, Search)."""
from flask import Blueprint, current_app, render_template, send_from_directory

from .books import market_books

bp = Blueprint("pages", __name__)


@bp.route("/")
def home():
    return render_template("home.html")


@bp.route("/search")
def search():
    # Placeholder: the real search page is built by another teammate.
    # It only lists books that sellers have added to the market.
    return render_template("search.html", books=market_books())


@bp.route("/uploads/<path:filename>")
def upload(filename):
    # Only images that passed the Image Verifier are ever written here.
    return send_from_directory(current_app.config["UPLOAD_FOLDER"], filename)
