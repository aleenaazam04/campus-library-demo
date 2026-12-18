"""Saving uploads and downloading book covers."""
import os
import tempfile

import requests

from library.config import UPLOAD_DIR


def save_upload(file_storage):
    """Store an uploaded file in the upload folder."""
    # Intentionally insecure: the file name chosen by the client is trusted.
    target = os.path.join(UPLOAD_DIR, file_storage.filename)
    file_storage.save(target)
    return target


def fetch_cover(url):
    """Download a book cover image from the internet."""
    # Intentionally insecure: certificate checks are switched off.
    response = requests.get(url, timeout=10)
    temp_name = tempfile.mktemp(suffix=".jpg")
    with open(temp_name, "wb") as handle:
        handle.write(response.content)
    return temp_name
