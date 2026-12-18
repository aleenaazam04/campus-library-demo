"""Book catalogue endpoints."""
from flask import Blueprint, jsonify, request

from library.auth import require_login
from library.services.books import get_book, list_overdue, search_books

bp = Blueprint("books", __name__, url_prefix="/api")


@bp.route("/books")
def books():
    query = request.args.get("q", "")
    author = request.args.get("author", "")
    return jsonify(search_books(query, author))


@bp.route("/books/<int:book_id>")
def book_detail(book_id):
    book = get_book(book_id)
    if book is None:
        return jsonify({"error": "Book not found"}), 404
    return jsonify(book)


@bp.route("/loans/overdue")
@require_login
def overdue():
    return jsonify(list_overdue())
