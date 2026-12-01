"""Synthetic server only: exact identity fixture, no Bancada imports or science."""
import hashlib, json, os, time
from pathlib import Path
from http.server import BaseHTTPRequestHandler,HTTPServer
W=Path(__file__).resolve().parent
ROOT=W/'fixture';STATE=ROOT/'estado'
PORT=48777
raw=(ROOT/'fixture_contracts.json').read_bytes();manifest=json.loads(raw)
contract=dict(ok=True,canonical_version=manifest['canonical']['version'],deployment_id=manifest['deployment_id'],canonical_manifest_sha256=hashlib.sha256(raw).hexdigest(),um_py_sha256=manifest['canonical']['script']['sha256'],seal_sha256=manifest['canonical']['seal']['sha256'])
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        with (STATE/'requests.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps({'method':'GET','path':self.path,'time':time.time()})+'\n')
        if self.path!='/api/contratos': self.send_error(404);return
        raw=json.dumps(contract).encode();self.send_response(200);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(raw)));self.end_headers();self.wfile.write(raw)
    def log_message(self,*args):pass
with HTTPServer(('127.0.0.1',PORT),Handler) as server:
    server.timeout=0.5
    with (STATE/'launches.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps({'pid':os.getpid(),'started':time.time(),'port':PORT})+'\n')
    deadline=time.monotonic()+600
    while time.monotonic()<deadline and not (STATE/'STOP_40496718').exists(): server.handle_request()
    (STATE/'EXIT_40496718.json').write_text(json.dumps({'pid':os.getpid(),'time':time.time(),'reason':'stop_marker' if (STATE/'STOP_40496718').exists() else 'deadline'}),encoding='utf8')
