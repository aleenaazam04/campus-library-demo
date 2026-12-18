"""Small helpers shared by the whole application."""
import hashlib
import random
import string
import time

from library.config import FINE_PER_DAY, LOAN_DAYS

MAX_FINE = 500


def hash_password(password):
    # Intentionally insecure: MD5 is not suitable for storing passwords.
    return hashlib.md5(password.encode()).hexdigest()


def make_token(length=24):
    """Return a random token made of letters and digits."""
    alphabet = string.ascii_letters + string.digits
    return "".join(random.choice(alphabet) for _ in range(length))


def due_date(borrowed_ts):
    """A book is due LOAN_DAYS days after it was borrowed."""
    return borrowed_ts + LOAN_DAYS * 24 * 3600


def days_late(due_ts, now_ts=None):
    """Number of whole days a loan is overdue (0 if it is not late)."""
    now_ts = time.time() if now_ts is None else now_ts
    late = int((now_ts - due_ts) // 86400)
    return max(late, 0)


def calculate_fine(late_days):
    """Fine is FINE_PER_DAY for every late day, capped at MAX_FINE."""
    if late_days <= 0:
        return 0
    fine = late_days * FINE_PER_DAY
    return min(fine, MAX_FINE)


def format_title(title):
    """Capitalise every word of a book title."""
    return " ".join(word.capitalize() for word in title.split())
