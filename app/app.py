from http.server import BaseHTTPRequestHandler, HTTPServer
from datetime import datetime

# From: https://en.wikipedia.org/wiki/0.0.0.0
# When a program binds to 0.0.0.0, it accepts connections from
# localhost (127.0.0.1), LAN IPs (e.g., 192.168.x.x) and public IPs
# (if configured and firewall allows it), while binding to 127.0.0.1
# only accepts connections from the same machine.

HOST = "0.0.0.0"
PORT = 8000


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):

        message = f"Hello World! Time: {datetime.now()}\n"

        # 1. Output in the container console
        print(message, end="", flush=True)

        # 2. Output in the shared file (log.txt)
        with open("/app/log.txt", "a") as f:
            f.write(message)

        # 3. Output in the HTTP response
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(message.encode())
        print(f"Request path: {self.path}")


server = HTTPServer((HOST, PORT), Handler)
print(f"Server running at http://{HOST}:{PORT}")
server.serve_forever()
