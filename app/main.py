"""A tiny web server for the GitHub Actions lab.

It serves three paths:
  /         an HTML page with the greeting and the running version
  /healthz  "ok", for health checks
  /version  the version (the Git commit SHA) baked into the image
"""
import html
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DEFAULT_MESSAGE = "Hello from the Cloud Native lab!"


def page(message, version):
    """Return the HTML page shown at /."""
    message = html.escape(message)
    version = html.escape(version)
    return (
        "<!doctype html>\n"
        f"<title>{message}</title>\n"
        f"<h1>{message}</h1>\n"
        f"<p>Version: <code>{version}</code></p>\n"
        "<p>Shipped by my GitHub Actions pipeline.</p>\n"
    )


def route(path, message, version):
    """Map a request path to (status code, content type, body)."""
    if path == "/":
        return 200, "text/html; charset=utf-8", page(message, version)
    if path == "/healthz":
        return 200, "text/plain; charset=utf-8", "ok\n"
    if path == "/version":
        return 200, "text/plain; charset=utf-8", version + "\n"
    return 404, "text/plain; charset=utf-8", "not found\n"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, content_type, body = route(
            self.path,
            os.getenv("WELCOME_MESSAGE", DEFAULT_MESSAGE),
            os.getenv("APP_VERSION", "dev"),
        )
        data = body.encode()
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def run():
    port = int(os.getenv("PORT", "8080"))
    print(f"Listening on port {port}")
    ThreadingHTTPServer(("", port), Handler).serve_forever()


if __name__ == "__main__":
    run()
