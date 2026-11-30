import urllib.request, sys
sys.stdout.reconfigure(encoding='utf-8')
from server import PORT, Handler, ThreadingHTTPServer

url=f'http://localhost:{PORT}'
try:
    with urllib.request.urlopen(url+'/api/status',timeout=2) as r:
        if r.status==200:
            print('Studio đã chạy tại '+url)
            raise SystemExit(0)
except OSError:pass
server=ThreadingHTTPServer(('127.0.0.1',PORT),Handler)
print('Trung Anh Học AI: '+url+'\nGiữ cửa sổ này mở. Nhấn Ctrl+C để dừng.',flush=True)
try:server.serve_forever()
except KeyboardInterrupt:server.server_close()
