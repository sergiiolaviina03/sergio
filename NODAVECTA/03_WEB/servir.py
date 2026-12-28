#!/usr/bin/env python3
"""Sirve la web en local aplicando las cabeceras de _headers y la página 404.

  python3 03_WEB/servir.py [--puerto 8080] [--dir 03_WEB/publicar] [--gzip]
"""
import argparse, fnmatch, functools, gzip
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def leer_cabeceras(raiz):
    reglas, patron = [], None
    f = raiz / '_headers'
    for l in f.read_text(encoding='utf-8').splitlines() if f.exists() else []:
        if l and not l[0].isspace():
            patron = l.strip()
        elif l.strip() and patron and ':' in l:
            k, v = l.strip().split(':', 1)
            reglas.append((patron, k, v.strip()))
    return reglas


class Manejador(SimpleHTTPRequestHandler):
    comprimir = False
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, '.woff2': 'font/woff2', '.webp': 'image/webp', '.js': 'text/javascript'}

    def end_headers(self):
        ruta = self.path.split('?')[0]
        for patron, k, v in self.reglas:
            if fnmatch.fnmatch(ruta, patron):
                self.send_header(k, v)
        super().end_headers()

    def send_head(self):
        ruta = Path(self.translate_path(self.path))
        if ruta.is_dir():
            ruta = ruta / 'index.html' if self.path.split('?')[0].endswith('/') else ruta
        if self.comprimir and ruta.is_file() and ruta.suffix in ('.html', '.css', '.js', '.svg', '.xml', '.txt') and 'gzip' in self.headers.get('Accept-Encoding', ''):
            import io
            datos = gzip.compress(ruta.read_bytes(), 6)
            self.send_response(200)
            self.send_header('Content-Type', self.guess_type(str(ruta)) + ('; charset=utf-8' if ruta.suffix != '.svg' else ''))
            self.send_header('Content-Encoding', 'gzip')
            self.send_header('Content-Length', str(len(datos)))
            self.end_headers()
            return io.BytesIO(datos)
        return super().send_head()

    def send_error(self, code, message=None, explain=None):
        pagina = Path(self.directory) / '404.html'
        if code == 404 and pagina.exists():
            datos = pagina.read_bytes()
            self.send_response(404)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(datos)))
            self.end_headers()
            if self.command != 'HEAD':
                self.wfile.write(datos)
            return
        super().send_error(code, message, explain)

    def log_message(self, *a):
        pass


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--puerto', type=int, default=8080)
    ap.add_argument('--dir', default=str(Path(__file__).resolve().parent / 'publicar'))
    ap.add_argument('--gzip', action='store_true')
    a = ap.parse_args()
    raiz = Path(a.dir).resolve()
    Manejador.reglas = leer_cabeceras(raiz)
    Manejador.comprimir = a.gzip
    print(f'http://127.0.0.1:{a.puerto}/  ({raiz})')
    ThreadingHTTPServer(('127.0.0.1', a.puerto), functools.partial(Manejador, directory=str(raiz))).serve_forever()
