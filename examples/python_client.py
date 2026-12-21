#!/usr/bin/env python3
"""Minimal paid Hermes call: POST -> 402 -> sign EIP-3009 -> retry with Payment-Signature.

pip install requests eth-account
PRIVATE_KEY=0x... python3 python_client.py summarize "Your text to summarize."
"""
import base64, json, os, secrets, sys, time
import requests
from eth_account import Account

BASE = "https://hermesmicroservice.theworkpc.com"
USDC = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"

task = sys.argv[1] if len(sys.argv) > 1 else "summarize"
prompt = sys.argv[2] if len(sys.argv) > 2 else "Hello world, this is a test."
key = os.environ["PRIVATE_KEY"]
acct = Account.from_key(key)

r = requests.post(f"{BASE}/{task}", json={"prompt": prompt}, timeout=60)
assert r.status_code == 402, r.text
ch = r.json()
acc = ch["accepts"][0]
now = int(time.time())
auth = {"from": acct.address, "to": acc["payTo"], "value": str(acc["amount"]),
        "validAfter": "0", "validBefore": str(now + 55),
        "nonce": "0x" + secrets.token_hex(32)}
domain = {"name": acc["extra"].get("name", "USD Coin"),
          "version": acc["extra"].get("version", "2"),
          "chainId": 8453, "verifyingContract": USDC}
types = {"TransferWithAuthorization": [
    {"name": "from", "type": "address"}, {"name": "to", "type": "address"},
    {"name": "value", "type": "uint256"}, {"name": "validAfter", "type": "uint256"},
    {"name": "validBefore", "type": "uint256"}, {"name": "nonce", "type": "bytes32"}]}
msg = {"from": auth["from"], "to": auth["to"], "value": int(auth["value"]),
       "validAfter": 0, "validBefore": int(auth["validBefore"]),
       "nonce": bytes.fromhex(auth["nonce"][2:])}
sig = Account.sign_typed_data(key, domain_data=domain, message_types=types,
                              message_data=msg).signature.hex()
if not sig.startswith("0x"):
    sig = "0x" + sig
payload = {"x402Version": 2, "resource": ch.get("resource") or {}, "accepted": acc,
           "payload": {"signature": sig, "authorization": auth}}
if ch.get("extensions"):
    payload["extensions"] = ch["extensions"]
hdr = base64.b64encode(json.dumps(payload, separators=(",", ":")).encode()).decode()

r2 = requests.post(f"{BASE}/{task}", json={"prompt": prompt},
                   headers={"Payment-Signature": hdr}, timeout=120)
print(r2.status_code)
print(r2.text[:1000])
