from demo import replay
from watch import probe
from http.server import HTTPServer, BaseHTTPRequestHandler
from threading import Thread


def test_incident_lifecycle(tmp_path):
    assert replay(tmp_path / "test.db") == [(15, 30)]


def test_real_http_probe():
    class Healthy(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
    with HTTPServer(("127.0.0.1", 0), Healthy) as server:
        worker = Thread(target=server.handle_request)
        worker.start()
        assert probe(f"http://127.0.0.1:{server.server_port}") == (True, "HTTP 200")
        worker.join()
