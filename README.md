# Crosscheck Ledger

![Crosscheck Ledger](cover.svg)

Live demo: https://ajengayukusu.github.io/crosscheck-ledger/

Do subnet miners agree, or are they only loud? Crosscheck Ledger measures the split before you trust the answer.

Built for the 2026 Bittensor Global Hackathon, Track 3: Build with Bittensor Subnets.

## What it does

One live check reads five keyless subnet routes, with no wallet and no API key:

- SN6 Numinous miner calls: decentralized knowledge graph calls, with each miner probability distribution.
- SN6 Numinous judged board: 256 miners scored against judged ground truth, with the field hit rate.
- SN50 Synth: public scorer status, read in the browser through a small CORS proxy in api/sn50.js because the subnet endpoint sends no CORS header.
- SN19 blockmachine: finalized Bittensor head through the free public RPC endpoint.
- SN64 Chutes: live model catalog with per-token pricing.

The disagreement histogram bins every miner peak certainty for the selected event. Mean peak certainty and mean distribution entropy turn a pile of miner calls into one readable verdict: miners lean one way, or miners are split.

Every route is labelled with its execution mode, latency, and cost. Locked routes stay labelled locked and are never counted as live. The evidence packet carries the selected event, route receipts, and your paper call, sealed with a SHA-256 hash. Download it, replay it, or tamper with it in the attack panel and watch replay reject it.

## Run it

```bash
python3 server.py
```

Open http://127.0.0.1:8765 and press Run live check.

Terminal proof, same five routes:

```bash
python3 crosscheck.py
```

## Honest limits

Submitted to the 2026 Bittensor Global Hackathon, Track 3. Demo https://ajengayukusu.github.io/crosscheck-ledger/ and video https://youtu.be/jhCaWOzCIWk . Rate limits apply at each subnet public route. SN64 Chutes model catalog is live keyless; Chutes inference and Desearch search returned 401 without a key, so inference is not counted as a live integration.

## Tests

```bash
python3 test_routes.py
```

Six live checks: SN6 distributions, SN6 judged board hit rate, SN50 scorer block, SN19 finalized head, SN64 model catalog, and packet tamper rejection.
