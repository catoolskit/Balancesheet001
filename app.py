"""
BS Annual Updater — Multi-Tool CA Dashboard
Auth + Upload-Based Plans + Admin Panel
05-Dec-2026: favicon added (favicon.py); duplicate init_db() call removed;
             1-hour file cleanup added (cleanup.py).
"""

import os

from database import init_db
from web import app
from favicon import register_favicon
from cleanup import register_cleanup

# Register every route (importing a module runs its @app.route lines)
import routes_auth  # noqa: F401
import routes_pages  # noqa: F401
import routes_converter  # noqa: F401
import routes_calc  # noqa: F401
import routes_admin  # noqa: F401
import routes_gst  # noqa: F401
import routes_tb  # noqa: F401
import routes_pdf_tb  # noqa: F401

# Tab icon on every page + /favicon.svg and /favicon.ico
register_favicon(app)
# Delete result/upload files older than 1 hour
register_cleanup(app)

init_db()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)