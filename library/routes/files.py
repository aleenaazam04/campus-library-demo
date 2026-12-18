"""File upload and download endpoints."""
import os

from flask import Blueprint, jsonify, request, send_file

from library.config import UPLOAD_DIR
from library.services.files import fetch_cover, save_upload

bp = Blueprint("files", __name__, url_prefix="/files")


@bp.route("/download")
def download():
    name = request.args.get("name", "")
    # Intentionally insecure: nothing stops "../" from leaving the upload folder.
    return send_file(os.path.join(UPLOAD_DIR, name))


@bp.route("/read")
def read_text():
    name = request.args.get("name", "")
    with open(os.path.join(UPLOAD_DIR, name), encoding="utf-8") as handle:
        return handle.read()


@bp.route("/upload", methods=["POST"])
def upload():
    stored = save_upload(request.files["file"])
    return jsonify({"stored_as": stored})


@bp.route("/cover")
def cover():
    return jsonify({"saved": fetch_cover(request.args.get("url", ""))})
