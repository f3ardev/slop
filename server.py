from http.server import HTTPServer, BaseHTTPRequestHandler
import json

stored = {"msg": "Hello from server!", "timestamp": ""}

class Handler(BaseHTTPRequestHandler):

    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def do_OPTIONS(self):
        self.send_response(200)
        self._cors()
        self.end_headers()

    def do_GET(self):
        if self.path == "/api/message":
            body = json.dumps(stored).encode()
            self.send_response(200)
            self._cors()
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)
            print(f"[GET]  /api/message  ->  {stored}")
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        if self.path == "/api/message":
            length = int(self.headers.get("Content-Length", 0))
            raw = self.rfile.read(length)
            try:
                data = json.loads(raw)
                stored["msg"] = data.get("msg", "")
                import datetime
                stored["timestamp"] = datetime.datetime.now().isoformat()
                print(f"[POST] /api/message  ->  stored: {stored['msg']}")
                resp = json.dumps({"ok": True, "stored": stored}).encode()
                self.send_response(200)
            except Exception as e:
                resp = json.dumps({"ok": False, "error": str(e)}).encode()
                self.send_response(400)
            self._cors()
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(resp)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        pass  # silence default access log, we print our own

if __name__ == "__main__":
    port = 8080
    print(f"Server running at http://localhost:{port}")
    print(f"  GET  http://localhost:{port}/api/message")
    print(f"  POST http://localhost:{port}/api/message")
    print("Press Ctrl+C to stop.\n")
    HTTPServer(("", port), Handler).serve_forever()
