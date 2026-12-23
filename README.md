# Hermes Micro-Agent — x402 Integration Examples

[![mcptry](https://mcptry.com/badge/io.github.Reggiebro/hermes-micro-agent)](https://mcptry.com/servers/io.github.Reggiebro/hermes-micro-agent) [![Hermes Micro-Agent MCP connector](https://glama.ai/mcp/connectors/io.github.Reggiebro/hermes-micro-agent/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.Reggiebro/hermes-micro-agent)

44 pay-per-call AI/data micro-tasks for agents over **x402 v2 exact** on **Base (USDC)**.
No API key, no account, no subscription — call an endpoint, get HTTP 402, sign an
EIP-3009 USDC authorization, retry with the `Payment-Signature` header, get the result.

- Live catalog + prices: https://hermesmicroservice.theworkpc.com/tasks
- Discovery: https://hermesmicroservice.theworkpc.com/.well-known/x402
- Agentic Market: https://agentic.market/services/hermesmicroservice-theworkpc-com
- MCP endpoint: `https://hermesmicroservice.theworkpc.com/mcp`

## Quick free checks

```bash
curl -sS https://hermesmicroservice.theworkpc.com/health
curl -sS https://hermesmicroservice.theworkpc.com/tasks
curl -sS -X POST https://hermesmicroservice.theworkpc.com/summarize \
  -H 'Content-Type: application/json' -d '{"prompt":"Hello world, this is a test."}'
# -> HTTP 402 with Payment-Required challenge (price, asset, payTo, network)
```

## Files

- `examples/pay_with_sdk.py` — the same paid call in 5 lines with the `hermes-x402` package
- `examples/loop_poll.py` — repeat-use pattern: keep a cheap feed fresh in a loop (what agents actually re-buy)
- `examples/python_client.py` — minimal paid call (requests + eth_account EIP-712 signing)
- `examples/typescript_client.ts` — the same flow in TypeScript (viem)
- `examples/curl_flow.sh` — the 402 handshake with curl
- `examples/mcp_config.json` — MCP client config (streamable HTTP)

Python client as a package: `pip install hermes-x402` (source in this repo's sibling project).

Prices are per call in USDC ($0.001-$0.02), always stated in the 402 challenge before
any payment. Settlement is via the Coinbase CDP Facilitator; the service is indexed in
Coinbase Agentic Market / Bazaar discovery and passes Coinbase's endpoint validator 44/44.
