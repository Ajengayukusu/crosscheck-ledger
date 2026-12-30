# Crosscheck Ledger

Do subnet miners agree, or are they only loud? Crosscheck Ledger measures the split before you trust the answer.

Built for the 2026 Bittensor Global Hackathon, Track 3: Build with Bittensor Subnets.

Live demo, no wallet and no API key: https://ajengayukusu.github.io/crosscheck-ledger/

## What it does

One live check reads three keyless subnet routes, with no wallet and no API key:

- SN6 Numinous: decentralized knowledge graph miner calls, with each miner probability distribution.
- SN50 Synth: public scorer status from the subnet data bucket.
- SN19 blockmachine: finalized Bittensor head through the free public RPC endpoint.

The disagreement scale plots every miner peak certainty for the selected event. Mean peak certainty and mean distribution entropy turn a pile of miner calls into one readable verdict: miners lean one way, or miners are split.

Every route is labelled with its execution mode, latency, and cost. Locked routes stay labelled locked and are never counted as live. The evidence packet carries the selected event, route receipts, and your paper call, sealed with a SHA-256 hash. Download it, replay it, or tamper with it in the attack panel and watch replay reject it.

## Run it

Open the live demo above and press Run live check, or run it locally:

```bash
python3 server.py
```

Open http://127.0.0.1:8765 and press Run live check.

Terminal proof, same three routes:

```bash
python3 crosscheck.py
```

## Honest limits

The final video and pitch are still in progress for the final submission. Rate limits apply at each subnet public route. Desearch search and Chutes inference returned 401 without a key during testing, so they are not counted as live integrations.
