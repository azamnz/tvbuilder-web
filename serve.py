# Локальный сервер для веб-версии TVBuilder-M (форк). Запуск: python3 serve.py
import http.server, functools, os
DIR = os.path.dirname(os.path.abspath(__file__))
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()
H.extensions_map.update({".wasm": "application/wasm", ".js": "application/javascript"})
print("TVBuilder (форк): http://127.0.0.1:8060")
http.server.ThreadingHTTPServer(("127.0.0.1", 8060), functools.partial(H, directory=DIR)).serve_forever()
