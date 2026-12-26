"""Servidor local para conferir o site. Uso: python ferramentas/servidor.py  -> http://localhost:4173"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class Servidor(ThreadingHTTPServer):
    request_queue_size = 128  # o padrão (5) recusa conexões quando há muitas fotos


SimpleHTTPRequestHandler.extensions_map.update({".avif": "image/avif", ".webp": "image/webp", ".js": "text/javascript", ".woff2": "font/woff2"})
raiz = Path(__file__).resolve().parent.parent
Servidor(("127.0.0.1", 4173), partial(SimpleHTTPRequestHandler, directory=str(raiz))).serve_forever()
