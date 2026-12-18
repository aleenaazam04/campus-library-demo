"""Campus Library Portal: a small Flask application for books, members and loans."""
import os

from flask import Flask

from .config import DEBUG, REPORT_DIR, UPLOAD_DIR
from .db import init_db
from .routes.admin import bp as admin_bp
from .routes.books import bp as books_bp
from .routes.files import bp as files_bp
from .routes.members import bp as members_bp
from .routes.pages import bp as pages_bp


def create_app():
    app = Flask(__name__, static_folder="../static", static_url_path="/static")
    app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
    app.config["DEBUG"] = DEBUG

    os.makedirs(UPLOAD_DIR, exist_ok=True)
    os.makedirs(REPORT_DIR, exist_ok=True)
    init_db()

    for blueprint in (pages_bp, books_bp, members_bp, files_bp, admin_bp):
        app.register_blueprint(blueprint)
    return app
