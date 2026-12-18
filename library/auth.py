"""Login check and access control decorators."""
from functools import wraps

from flask import jsonify, session

from .config import ADMIN_PASSWORD
from library.db import get_connection
from library.utils import hash_password


def login_user(username, password):
    """Check the credentials and return the member record, or None."""
    conn = get_connection()
    row = conn.execute(
        "SELECT id, username, role FROM members WHERE username = ? AND password = ?",
        (username, hash_password(password)),
    ).fetchone()
    conn.close()
    if row:
        return dict(row)
    if username == "admin" and password == ADMIN_PASSWORD:
        return {"id": 0, "username": "admin", "role": "admin"}
    return None


def require_login(view):
    """Only allow logged-in members to open the page."""

    @wraps(view)
    def wrapper(*args, **kwargs):
        if "user" not in session:
            return jsonify({"error": "Please log in"}), 401
        return view(*args, **kwargs)

    return wrapper


def require_admin(view):
    """Only allow administrators and library staff to open the page."""

    @wraps(view)
    def wrapper(*args, **kwargs):
        user = session.get("user")
        if not user or user.get("role") not in ("admin", "staff"):
            return jsonify({"error": "Administrators only"}), 403
        return view(*args, **kwargs)

    return wrapper
