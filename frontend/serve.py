#!/usr/bin/env python3
"""
Simple HTTP server for serving the frontend.
Run from the frontend directory to serve on http://127.0.0.1:5500
"""
import http.server
import socketserver
import os

PORT = 5500
os.chdir(os.path.dirname(os.path.abspath(__file__)))

Handler = http.server.SimpleHTTPRequestHandler
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Frontend server running at http://127.0.0.1:{PORT}/")
    print("Open http://127.0.0.1:5500/index.html in your browser")
    print("Press Ctrl+C to stop")
    httpd.serve_forever()
