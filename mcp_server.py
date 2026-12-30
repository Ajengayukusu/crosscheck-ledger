"""Crosscheck Ledger MCP server (stdio, JSON-RPC). Tools: live_check, route_status."""
import json, sys, urllib.request

def fetch(url, payload=None):
    req = urllib.request.Request(url, data=json.dumps(payload).encode() if payload else None,
        headers={"user-agent": "CrosscheckLedger/1.0", "content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())

def live_check():
    calls = fetch("https://api.numinouslabs.io/api/v3/dkg/calls")
    board = fetch("https://api.numinouslabs.io/api/v3/dkg/board")
    ms = board["miners"]
    right = sum(m["statements_right"] for m in ms); wrong = sum(m["statements_wrong"] for m in ms)
    return {"events": len(calls["events"]),
            "miner_calls": sum(len(e["calls"]) for e in calls["events"]),
            "judged_miners": len(ms),
            "field_hit_rate": round(right / (right + wrong), 4)}

TOOLS = [{"name": "live_check", "description": "Read SN6 miner calls and the judged board live, keyless.",
          "inputSchema": {"type": "object", "properties": {}}}]

for line in sys.stdin:
    msg = json.loads(line); mid = msg.get("id"); method = msg.get("method")
    if method == "initialize":
        out = {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}},
               "serverInfo": {"name": "crosscheck-ledger", "version": "1.0"}}
    elif method == "tools/list":
        out = {"tools": TOOLS}
    elif method == "tools/call":
        out = {"content": [{"type": "text", "text": json.dumps(live_check())}]}
    else:
        continue
    print(json.dumps({"jsonrpc": "2.0", "id": mid, "result": out}), flush=True)
