#!/usr/bin/env python3
"""Repeat-use example: keep a cheap feed fresh in a loop.

Agents rarely buy a one-off utility - they re-buy a feed that must stay fresh
(gas, funding, prices). This polls one task on an interval using the pip package.

pip install hermes-x402
PRIVATE_KEY=0x... python3 loop_poll.py gas_price 60
"""
import os
import sys
import time

from hermes_x402 import HermesClient

task = sys.argv[1] if len(sys.argv) > 1 else "gas_price"
interval = int(sys.argv[2]) if len(sys.argv) > 2 else 60
prompt = sys.argv[3] if len(sys.argv) > 3 else ""
h = HermesClient()
key = os.environ["PRIVATE_KEY"]

print(f"polling {task} every {interval}s (Ctrl+C to stop)")
while True:
    started = time.time()
    try:
        out = h.call(task, prompt, key)
        print(f"{time.strftime('%H:%M:%S')} {task}: {str(out)[:200]}")
    except Exception as e:  # a failed task is not charged; just retry next tick
        print(f"{time.strftime('%H:%M:%S')} {task}: error {e}")
    time.sleep(max(1, interval - (time.time() - started)))
