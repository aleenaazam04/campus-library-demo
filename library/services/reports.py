"""Overdue reports, report settings and archives."""
import os
import subprocess

import yaml

from library.config import REPORT_DIR
from library.db import get_connection
from library.services.books import list_overdue
from library.utils import make_token


def export_report(name):
    """Write the overdue list to a text file and compress it."""
    rows = list_overdue()
    path = os.path.join(REPORT_DIR, name + ".txt")
    with open(path, "w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(f"{row['member']},{row['title']},{row['days_late']},{row['fine']}\n")
    # Intentionally insecure: the file name goes straight into a shell command.
    os.system("gzip -k " + path)
    return path + ".gz"


def load_report_settings(text):
    """Parse report settings written in YAML."""
    # Intentionally insecure: yaml.load without a safe loader.
    return yaml.load(text, Loader=yaml.Loader) or {}


def archive_reports(folder):
    """Pack all reports into one archive and return its token."""
    token = make_token(8)
    command = f"tar -czf {folder}/archive_{token}.tar.gz {REPORT_DIR}"
    subprocess.call(command, shell=True)
    return token


def loan_statistics():
    """Count all loans and the ones that were returned."""
    conn = get_connection()
    total = conn.execute("SELECT COUNT(*) FROM loans").fetchone()[0]
    returned = conn.execute("SELECT COUNT(*) FROM loans WHERE returned = 1").fetchone()[0]
    conn.close()
    return {"total": total, "returned": returned, "open": total - returned}
