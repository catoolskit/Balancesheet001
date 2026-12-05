# Added 05-Dec-2026. Site favicon (teal "CA" tile + amber dot) for every page.
# Serves /favicon.svg and /favicon.ico, and adds the <link rel="icon"> tag to
# every HTML page automatically, so no page file needs editing.
from flask import Response

FAVICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" rx="14" fill="#0F766E"/>
<text x="29" y="43" text-anchor="middle" font-family="Arial,Helvetica,sans-serif"
      font-size="30" font-weight="800" fill="#FFFFFF" letter-spacing="-1">CA</text>
<circle cx="52" cy="13" r="6" fill="#F59E0B"/>
</svg>"""

_LINK = '<link rel="icon" type="image/svg+xml" href="/favicon.svg">'


def register_favicon(app):
    @app.route("/favicon.svg")
    @app.route("/favicon.ico")
    def favicon():
        r = Response(FAVICON_SVG, mimetype="image/svg+xml")
        r.headers["Cache-Control"] = "public, max-age=604800"
        return r

    @app.after_request
    def add_favicon_link(response):
        # Only touch normal HTML pages; never file downloads or redirects.
        try:
            if (response.status_code == 200
                    and response.mimetype == "text/html"
                    and not response.direct_passthrough):
                html = response.get_data(as_text=True)
                if "<head>" in html and 'rel="icon"' not in html:
                    response.set_data(html.replace("<head>", "<head>" + _LINK, 1))
        except Exception:
            pass
        return response
