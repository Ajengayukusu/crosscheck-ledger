#!/usr/bin/env python3
"""Crosscheck Ledger CLI: same three keyless live routes, terminal proof."""
import json, sys, urllib.request
sys.path.insert(0, ".")
from server import fetch

routes = [
    fetch("SN6 Numinous DKG calls", "https://api.numinouslabs.io/api/v3/dkg/calls"),
    fetch("SN50 Synth public status", "https://sn50-validator-test-450480.s3.us-east-2.amazonaws.com/v1/latest/status.json"),
    fetch("SN19 blockmachine finalized head", "https://rpc.blockmachine.io", {"jsonrpc": "2.0", "id": 1, "method": "chain_getFinalizedHead", "params": []}),
]
for r in routes:
    mode = "LIVE_KEYLESS" if r["ok"] else "FAILED_VISIBLE"
    print(f"{r['name']}: {mode} HTTP {r['status']} {r['latency_ms']} ms $0")
print(json.dumps({"live": sum(r["ok"] for r in routes), "total": 3}))
