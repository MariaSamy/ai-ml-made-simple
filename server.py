import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.split('?', 1)[0] not in ('/', '/index.html', '/lessons.js'):
            self.send_error(404)
            return
        super().do_GET()

    def do_HEAD(self):
        if self.path.split('?', 1)[0] not in ('/', '/index.html', '/lessons.js'):
            self.send_error(404)
            return
        super().do_HEAD()

ThreadingHTTPServer(('0.0.0.0', int(os.environ.get('PORT', '10000'))), Handler).serve_forever()
