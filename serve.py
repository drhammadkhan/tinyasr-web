#!/usr/bin/env python3
"""Local static server with COOP/COEP headers for multi-threaded WebAssembly."""
import http.server
import os
import sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class COOPHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        self.send_header("Cross-Origin-Resource-Policy", "cross-origin")
        super().end_headers()

COOPHandler.extensions_map[".wasm"] = "application/wasm"

print(f"Serving TinyASRWeb at http://localhost:{PORT}")
http.server.ThreadingHTTPServer(("0.0.0.0", PORT), COOPHandler).serve_forever()
