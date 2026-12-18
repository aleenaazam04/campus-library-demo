"""Fill the database with a few sample books, members and loans."""
import time

from library.db import get_connection, init_db
from library.utils import due_date, hash_password

BOOKS = [
    ("Clean Code", "Robert Martin", 2008),
    ("The Pragmatic Programmer", "Andrew Hunt", 1999),
    ("Introduction to Algorithms", "Thomas Cormen", 2009),
    ("Designing Data-Intensive Applications", "Martin Kleppmann", 2017),
    ("Python Crash Course", "Eric Matthes", 2019),
    ("Eloquent JavaScript", "Marijn Haverbeke", 2018),
]

MEMBERS = [
    ("aisha", "student123", "student"),
    ("bilal", "student456", "student"),
    ("librarian", "books2026", "staff"),
]


def seed():
    init_db()
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM loans")
    cur.execute("DELETE FROM books")
    cur.execute("DELETE FROM members")
    cur.executemany("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", BOOKS)
    for username, password, role in MEMBERS:
        cur.execute(
            "INSERT INTO members (username, password, role) VALUES (?, ?, ?)",
            (username, hash_password(password), role),
        )
    now = time.time()
    # two loans that are already overdue, one that is still on time
    cur.execute("INSERT INTO loans (book_id, member_id, due_ts, returned) VALUES (1, 1, ?, 0)", (due_date(now - 30 * 86400),))
    cur.execute("INSERT INTO loans (book_id, member_id, due_ts, returned) VALUES (3, 2, ?, 0)", (due_date(now - 20 * 86400),))
    cur.execute("INSERT INTO loans (book_id, member_id, due_ts, returned) VALUES (5, 1, ?, 0)", (due_date(now),))
    conn.commit()
    conn.close()


if __name__ == "__main__":
    seed()
    print("Sample data added.")
