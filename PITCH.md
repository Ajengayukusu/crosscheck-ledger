# Crosscheck Ledger

Agreement you can measure.

## Problem
Subnet miners can sound certain and still disagree. A confident answer hides the split behind it, and nobody can replay how it was reached.

## Product
One live check reads five keyless Bittensor routes in the browser: SN6 miner calls, SN6 judged board, SN50 scorer state, SN19 finalized head, SN64 model catalog. No wallet, no API key, $0 per check.

The disagreement histogram bins every miner by certainty. Mean certainty and entropy give one verdict: miners lean one way, or miners are split. The judged board adds ground truth: the field hit rate across judged statements, so certainty is never confused with correctness.

Every check seals an evidence packet with a SHA-256 hash. Download it, replay it, tamper with it. Replay rejects the fake. Locked routes stay labelled locked.

## Who pays
Subnet consumers and validator operators who route work by miner output and need a disagreement signal before trusting it. Free public check, paid API and MCP access for teams embedding the signal. MCP server included: `python3 mcp_server.py`.

## Proof
Live demo, open source, four live route tests plus tamper rejection, checkpoint 2 and 3 submitted, build in public thread posted.

## Ask
Track 3, Build with Bittensor Subnets. Crosscheck Ledger turns miner disagreement into a measured, replayable signal the ecosystem can build on.
