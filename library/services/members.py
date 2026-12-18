"""Member lookup and registration."""
from library.db import get_connection
from library.utils import hash_password


def find_member(username):
    """Return the members whose username matches."""
    conn = get_connection()
    cur = conn.cursor()
    # Intentionally insecure: string formatting inside an SQL query.
    cur.execute("SELECT id, username, role FROM members WHERE username = '%s'" % username)
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows


def register_member(username, password, role="student"):
    """Create a new member. The password is stored as a hash."""
    conn = get_connection()
    conn.execute(
        "INSERT INTO members (username, password, role) VALUES (?, ?, ?)",
        (username, hash_password(password), role),
    )
    conn.commit()
    conn.close()
