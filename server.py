#!/usr/bin/env python3
"""Local Crosscheck Ledger server. Stdlib only, no keys, no wallet."""
import json, time, urllib.request, urllib.error
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

ROOT = Path(__file__).parent

def fetch(name, url, body=None, attempt=1):
    started = time.time()
    try:
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json", "User-Agent": "CrosscheckLedger/0.1"})
        with urllib.request.urlopen(req, timeout=30) as res:
            payload = json.loads(res.read().decode("utf-8"))
            return {"name": name, "ok": True, "status": res.status, "latency_ms": round((time.time() - started) * 1000), "cost_usd": 0, "auth": "keyless", "data": payload}
    except urllib.error.HTTPError as e:
        return {"name": name, "ok": False, "status": e.code, "latency_ms": round((time.time() - started) * 1000), "cost_usd": 0, "auth": "keyless", "error": e.read(300).decode("utf-8", "replace")}
    except Exception as e:
        if attempt < 2:
            return fetch(name, url, body, attempt + 1)
        return {"name": name, "ok": False, "status": None, "latency_ms": round((time.time() - started) * 1000), "cost_usd": 0, "auth": "keyless", "error": f"{type(e).__name__}: {e}"}

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)
    def log_message(self, *args):
        pass
    def send_json(self, obj, status=200):
        body = json.dumps(obj).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        if self.path == "/api/live":
            sn6 = fetch("SN6 Numinous DKG calls", "https://api.numinouslabs.io/api/v3/dkg/calls")
            sn50 = fetch("SN50 Synth public status", "https://sn50-validator-test-450480.s3.us-east-2.amazonaws.com/v1/latest/status.json")
            sn19 = fetch("SN19 blockmachine finalized head", "https://rpc.blockmachine.io", {"jsonrpc": "2.0", "id": 1, "method": "chain_getFinalizedHead", "params": []})
            self.send_json({"checked_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "routes": [sn6, sn50, sn19]})
            return
        if self.path == "/api/locked":
            probe = fetch("SN22 Desearch search", "https://api.desearch.ai/search", {"prompt": "Bittensor", "tools": ["web"], "count": 1})
            probe["execution_mode"] = "LOCKED_401" if probe["status"] == 401 else "UNEXPECTED"
            self.send_json(probe)
            return
        super().do_GET()

if __name__ == "__main__":
    print("Crosscheck Ledger at http://127.0.0.1:8765")
    ThreadingHTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
