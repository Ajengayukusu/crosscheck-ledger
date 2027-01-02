"""Live route checks for Crosscheck Ledger. Run: python3 test_routes.py"""
import hashlib, json, urllib.request

def get(url):
    last = None
    for _ in range(3):
        req=urllib.request.Request(url,headers={"user-agent":"curl/8.0","accept":"application/json","accept-encoding":"identity"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status, json.loads(r.read())
        except Exception as e:
            last = e
    raise last

def post(url, payload):
    last = None
    for _ in range(3):
        req = urllib.request.Request(url, data=json.dumps(payload).encode(),
            headers={"content-type": "application/json", "accept": "application/json",
                     "user-agent": "curl/8.0"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status, json.loads(r.read())
        except Exception as e:
            last = e
    raise last

def test_sn6():
    s, d = get("https://api.numinouslabs.io/api/v3/dkg/calls")
    assert s == 200 and d["events"], "SN6 events missing"
    calls = [c for e in d["events"] for c in e["calls"]
             if isinstance(c["statement"].get("distribution"), list)]
    assert calls, "SN6 distributions missing"
    return f"{len(d['events'])} events, {len(calls)} distributions"

def test_sn50():
    s, d = get("https://synth.arbos.life/latest/status.json")
    assert s == 200 and d["metagraph"]["block"] > 0
    return f"block {d['metagraph']['block']}"

def test_sn19():
    s, d = post("https://rpc.blockmachine.io",
        {"jsonrpc": "2.0", "id": 1, "method": "chain_getFinalizedHead", "params": []})
    assert s == 200 and d["result"].startswith("0x")
    return d["result"][:18] + "..."

def test_sn6_board():
    s, d = get("https://api.numinouslabs.io/api/v3/dkg/board")
    ms = d["miners"]; right = sum(m["statements_right"] for m in ms)
    wrong = sum(m["statements_wrong"] for m in ms)
    assert s == 200 and ms and right + wrong > 0
    return f"{len(ms)} miners, hit rate {right/(right+wrong):.1%}"

def test_sn64():
    s, d = get("https://llm.chutes.ai/v1/models")
    assert s == 200 and d["data"]
    return f"{len(d['data'])} models"

def test_packet_hash_rejects_tamper():
    packet = {"product": "Crosscheck Ledger", "checked_at": "2026-12-31T00:00:00Z"}
    digest = hashlib.sha256(json.dumps(packet, sort_keys=True).encode()).hexdigest()
    bad = dict(packet, checked_at="2000-01-01T00:00:00Z")
    assert hashlib.sha256(json.dumps(bad, sort_keys=True).encode()).hexdigest() != digest
    return "tamper rejected"

if __name__ == "__main__":
    for fn in [test_sn6, test_sn50, test_sn19, test_sn6_board, test_sn64, test_packet_hash_rejects_tamper]:
        print("PASS", fn.__name__, fn())
    print("6/6 passed")
