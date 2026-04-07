import os
from http.server import SimpleHTTPRequestHandler, HTTPServer

# Simple fallback to load .env file if it exists (no external dependencies needed)
if os.path.exists('.env'):
    with open('.env') as f:
        for line in f:
            line = line.strip()
            if '=' in line and not line.startswith('#'):
                key, val = line.split('=', 1)
                os.environ[key.strip()] = val.strip().strip("'\"")

class CustomHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        # Intercept /env.js to serve environment variables dynamically
        if self.path == '/env.js':
            self.send_response(200)
            self.send_header('Content-type', 'application/javascript')
            self.end_headers()
            api_key = os.environ.get('GEMINI_API_KEY', '')
            self.wfile.write(f'const SERVER_API_KEY = "{api_key}";'.encode('utf-8'))
        else:
            # Serve normal static files (index.html, etc)
            super().do_GET()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    server = HTTPServer(('', port), CustomHandler)
    print(f"Server running on http://localhost:{port}")
    print("Serving dynamic /env.js with server secrets...")
    server.serve_forever()
