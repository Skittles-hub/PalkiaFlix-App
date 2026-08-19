import os
import re
import http.server
import socketserver

class RangeRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        super().end_headers()

    def send_head(self):
        path = self.translate_path(self.path)
        if os.path.isdir(path):
            return super().send_head()

        if not os.path.exists(path):
            return super().send_head()

        range_header = self.headers.get('Range')
        if not range_header:
            return super().send_head()

        size = os.path.getsize(path)
        m = re.search(r'bytes=(\d+)-(\d*)', range_header)
        if not m:
            return super().send_head()

        start = int(m.group(1))
        end = m.group(2)
        end = int(end) if end else size - 1

        if start >= size:
            self.send_error(416, 'Requested Range Not Satisfiable')
            return None

        self.send_response(206)
        self.send_header('Content-Type', self.guess_type(path))
        self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
        self.send_header('Content-Length', str(end - start + 1))
        self.send_header('Accept-Ranges', 'bytes')
        self.end_headers()

        f = open(path, 'rb')
        f.seek(start)
        return f

PORT = 3000
handler = RangeRequestHandler
# Permitir reutilizar el puerto rápidamente si se reinicia
socketserver.TCPServer.allow_reuse_address = True

try:
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        print(f"Servidor PalkiaFlix con soporte de video en puerto {PORT}")
        print(f"Direccion para el emulador: http://10.0.2.2:{PORT}/catalogo.json")
        httpd.serve_forever()
except Exception as e:
    print(f"Error al iniciar el servidor: {e}")
