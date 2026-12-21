#!/bin/bash
# The x402 handshake with curl (free checks + one paid call pattern).
# 1) Free: see the price list
curl -sS https://hermesmicroservice.theworkpc.com/tasks
# 2) Unpaid call -> HTTP 402 Payment Required (amount, asset, payTo, network)
curl -sS -i -X POST https://hermesmicroservice.theworkpc.com/summarize \
  -H 'Content-Type: application/json' -d '{"prompt":"Hello world, this is a test."}'
# 3) Sign a USDC transferWithAuthorization (EIP-3009) for the quoted amount to payTo,
#    then retry the same request with header:
#      Payment-Signature: <base64 PaymentPayload>
# See examples/python_client.py for a complete, runnable implementation.
