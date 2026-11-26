import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

import pytest
from playwright.sync_api import sync_playwright

from config import MOCK_HOST, MOCK_PORT, PROJECT_ROOT, SCREENSHOTS_DIR


class QuietHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PROJECT_ROOT / "mock_site"), **kwargs)

    def log_message(self, format, *args):
        pass


@pytest.fixture(scope="session")
def mock_server():
    server = ThreadingHTTPServer((MOCK_HOST, MOCK_PORT), QuietHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://{MOCK_HOST}:{MOCK_PORT}/"
    server.shutdown()
    server.server_close()


@pytest.fixture
def page():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        test_page = context.new_page()
        test_page.set_default_timeout(15000)
        yield test_page
        context.close()
        browser.close()


@pytest.fixture(autouse=True)
def screenshots_directory():
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
