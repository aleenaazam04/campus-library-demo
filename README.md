# Campus Library Portal

A small web application that a university library could use to manage its catalogue, members and
loans. It is built with Flask (Python) and a few plain JavaScript modules for the browser.

**This project is intentionally insecure.** It was written as a test project for security scanners
and code-understanding tools. Do not deploy it or use it with real data.

## Features

- Search the book catalogue by title and author
- Member registration and login
- Overdue loans with an automatic fine (5 per late day, capped at 500)
- Administrator tools: overdue report export, report settings, backup restore and a custom filter
- File upload and download for attachments, and book cover download from a web address

## Tech stack

- Python 3.12, Flask, SQLite, Requests, PyYAML
- Browser JavaScript using ES modules (no build step)

## Project structure

- `app.py` starts the web server
- `seed.py` adds sample books, members and loans
- `library/` is the Python package: `config.py`, `db.py`, `utils.py`, `auth.py`
- `library/routes/` holds the web endpoints (books, members, files, admin, pages)
- `library/services/` holds the business logic (books, members, reports, files)
- `static/` holds the web page and the JavaScript modules in `static/js/`
- `tests/` holds unit tests for the helper functions

## Getting started

```
pip install -r requirements.txt
python seed.py
python app.py
```

Then open http://localhost:5000
