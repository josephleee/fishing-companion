#!/Users/joseph/.hermes/hermes-agent/venv/bin/python3
"""Simple HTTP server that serves fishing-app.html at the root."""
import http.server
import os

PORT = 8001
HTML_FILE = os.path.join(os.path.dirname(__file__), "fishing-app.html")

class FishingHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/" or self.path == "/index.html":
            self.path = "/fishing-app.html"
        return super().do_GET()

    def do_POST(self):
        # Allow POST for app features
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"status":"ok"}')

if __name__ == "__main__":
    os.chdir(os.path.dirname(__file__))
    server = http.server.HTTPServer(("0.0.0.0", PORT), FishingHandler)
    print(f"Fishing App server on port {PORT}")
    server.serve_forever()
