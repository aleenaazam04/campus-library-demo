"""Catalogue search and overdue loans."""
import time

from library.db import get_connection
from library.utils import calculate_fine, days_late


def search_books(title="", author=""):
    """Search the catalogue by title and author."""
    conn = get_connection()
    cur = conn.cursor()
    # Intentionally insecure: user text is formatted straight into the SQL query.
    cur.execute(f"SELECT id, title, author, year FROM books WHERE title LIKE '%{title}%' AND author LIKE '%{author}%'")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows


def get_book(book_id):
    """Safe lookup: this one uses a parameterised query."""
    conn = get_connection()
    row = conn.execute(
        "SELECT id, title, author, year FROM books WHERE id = ?", (book_id,)
    ).fetchone()
    conn.close()
    return dict(row) if row else None


def list_overdue():
    """Return every unreturned loan that is past its due date, with the fine."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT l.id, b.title, m.username, l.due_ts "
        "FROM loans l JOIN books b ON b.id = l.book_id "
        "JOIN members m ON m.id = l.member_id WHERE l.returned = 0"
    ).fetchall()
    conn.close()

    now = time.time()
    overdue = []
    for row in rows:
        late = days_late(row["due_ts"], now)
        if late > 0:
            overdue.append({
                "loan_id": row["id"],
                "title": row["title"],
                "member": row["username"],
                "days_late": late,
                "fine": calculate_fine(late),
            })
    return overdue
