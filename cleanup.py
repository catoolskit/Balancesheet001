# Added 05-Dec-2026. Deletes old files from the server's temporary folders.
# Render gives every server a temporary disk; the tools keep files in
#   /tmp/bs_uploads  (uploaded files — normally deleted right after processing)
#   /tmp/bs_outputs  (result files waiting to be downloaded)
# This sweep removes anything older than 1 hour. It runs at most once every
# 10 minutes, triggered by normal page visits — no Render setting needed.
import os
import threading
import time

from settings import OUTPUT_DIR, UPLOAD_DIR

MAX_AGE_SECONDS = 60 * 60      # delete files older than 1 hour
_SWEEP_EVERY    = 10 * 60      # check at most every 10 minutes
_last_sweep = 0.0
_lock = threading.Lock()


def sweep_old_files(max_age=MAX_AGE_SECONDS):
    now = time.time()
    removed = 0
    for folder in (OUTPUT_DIR, UPLOAD_DIR):
        try:
            names = os.listdir(folder)
        except FileNotFoundError:
            continue
        for name in names:
            path = os.path.join(folder, name)
            try:
                if os.path.isfile(path) and now - os.path.getmtime(path) > max_age:
                    os.remove(path)
                    removed += 1
            except OSError:
                pass
    return removed


def register_cleanup(app):
    @app.before_request
    def _maybe_sweep():
        global _last_sweep
        now = time.time()
        if now - _last_sweep < _SWEEP_EVERY:
            return
        with _lock:
            if now - _last_sweep < _SWEEP_EVERY:
                return
            _last_sweep = now
        try:
            n = sweep_old_files()
            if n:
                app.logger.info("cleanup: removed %d old file(s)", n)
        except Exception:
            pass