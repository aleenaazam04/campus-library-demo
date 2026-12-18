"""Member endpoints: search, profile, register and login."""
from flask import Blueprint, jsonify, request, session

from library.auth import login_user, require_login
from library.db import get_connection
from library.services.members import find_member, register_member

bp = Blueprint("members", __name__, url_prefix="/api")


@bp.route("/members/search")
@require_login
def search_members():
    name = request.args.get("name", "")
    conn = get_connection()
    cur = conn.cursor()
    # Intentionally insecure: the search text is joined into the SQL query.
    cur.execute("SELECT id, username, role FROM members WHERE username LIKE '%" + name + "%'")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return jsonify(rows)


@bp.route("/members/<username>")
def member_profile(username):
    return jsonify(find_member(username))


@bp.route("/register", methods=["POST"])
def register():
    data = request.get_json(force=True)
    register_member(data["username"], data["password"])
    return jsonify({"status": "registered"}), 201


@bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(force=True)
    user = login_user(data.get("username", ""), data.get("password", ""))
    if user is None:
        return jsonify({"error": "Wrong username or password"}), 401
    session["user"] = user
    return jsonify({"status": "ok", "role": user["role"]})
