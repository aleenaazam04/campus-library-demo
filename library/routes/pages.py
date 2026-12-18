"""Home page and a few small public pages."""
import os

from flask import Blueprint, redirect, render_template_string, request, send_from_directory

from library.config import BASE_DIR
from library.utils import format_title

bp = Blueprint("pages", __name__)


@bp.route("/")
def index():
    return send_from_directory(os.path.join(BASE_DIR, "static"), "index.html")


@bp.route("/welcome")
def welcome():
    name = request.args.get("name", "reader")
    # Intentionally insecure: user input becomes part of the template itself.
    template = "<h1>Welcome, " + name + "!</h1><p>Browse today's picks on the home page.</p>"
    return render_template_string(template)


@bp.route("/go")
def go():
    # Intentionally insecure: redirects to any address given in the URL.
    return redirect(request.args.get("next", "/"))


@bp.route("/title")
def title():
    return format_title(request.args.get("text", ""))
