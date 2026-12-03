# Split out of app.py on 03-Dec-2026. Code moved unchanged.
from flask import Flask
from flask import jsonify
from flask import request
import os
import secrets



app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", secrets.token_hex(32))
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024

# ── Global error handlers — ensure /process NEVER returns HTML ────────────
@app.errorhandler(500)
def handle_500(e):
    if request.path == "/process":
        return jsonify({"status": "error", "message": f"Server error: {e}"}), 500
    return "Internal Server Error", 500

@app.errorhandler(Exception)
def handle_exception(e):
    from werkzeug.exceptions import HTTPException
    if isinstance(e, HTTPException):
        return e  # pass 404, 403, etc. through unchanged — DO NOT raise them
    if request.path == "/process":
        return jsonify({"status": "error", "message": f"Server error: {e}"}), 500
    raise e
