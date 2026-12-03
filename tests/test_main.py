from app.main import DEFAULT_MESSAGE, route


def test_home_page_shows_the_default_greeting():
    status, content_type, body = route("/", DEFAULT_MESSAGE, "dev")
    assert status == 200
    assert content_type.startswith("text/html")
    assert "<h1>Hello from the Cloud Native lab!</h1>" in body


def test_home_page_shows_the_version():
    _, _, body = route("/", DEFAULT_MESSAGE, "3f9c1e2")
    assert "<code>3f9c1e2</code>" in body


def test_message_is_html_escaped():
    _, _, body = route("/", "<script>alert(1)</script>", "dev")
    assert "<script>" not in body


def test_health_check():
    assert route("/healthz", DEFAULT_MESSAGE, "dev") == (
        200, "text/plain; charset=utf-8", "ok\n")


def test_version_endpoint_returns_the_version():
    status, _, body = route("/version", DEFAULT_MESSAGE, "3f9c1e2")
    assert status == 200
    assert body.strip() == "3f9c1e2"


def test_unknown_path_is_404():
    status, _, _ = route("/nope", DEFAULT_MESSAGE, "dev")
    assert status == 404
