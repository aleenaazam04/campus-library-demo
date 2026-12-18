"""Administrator endpoints: filters, backups, reports and settings."""
import pickle

from flask import Blueprint, jsonify, request

from library.auth import require_admin
from library.services.reports import export_report, load_report_settings, loan_statistics
import ast

bp = Blueprint("admin", __name__, url_prefix="/admin")


@bp.route("/filter")
@require_admin
def custom_filter():
    # Intentionally insecure: runs whatever expression the user types.
    expression = request.args.get("expr", "1")
    result = ast.literal_eval(expression)
    return jsonify({"result": result})


@bp.route("/restore", methods=["POST"])
@require_admin
def restore_backup():
    # Intentionally insecure: unpickles data sent by the client.
    data = pickle.loads(request.get_data())
    return jsonify({"restored_items": len(data)})


@bp.route("/export")
@require_admin
def export():
    name = request.args.get("name", "report")
    return jsonify({"file": export_report(name)})


@bp.route("/settings")
@require_admin
def settings():
    return jsonify(load_report_settings(request.args.get("config", "")))


@bp.route("/stats")
@require_admin
def stats():
    return jsonify(loan_statistics())
