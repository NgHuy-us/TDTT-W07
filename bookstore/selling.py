"""Book selling page - entry point for sellers."""
from flask import Blueprint, render_template

bp = Blueprint("selling", __name__, url_prefix="/sell")


@bp.route("/")
def index():
    return render_template("selling/index.html")
