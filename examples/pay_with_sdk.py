#!/usr/bin/env python3
"""Same paid call as python_client.py, but using the pip package.

pip install hermes-x402
PRIVATE_KEY=0x... python3 pay_with_sdk.py summarize "Your text to summarize."
"""
import os
import sys

from hermes_x402 import HermesClient

task = sys.argv[1] if len(sys.argv) > 1 else "summarize"
prompt = sys.argv[2] if len(sys.argv) > 2 else "Hello world, this is a test."

h = HermesClient()
prices = h.tasks()
print(f"{len(prices)} tasks, e.g. {task} = {prices.get(task)} USDC")

# pays the live 402 challenge and returns the JSON result
print(h.call(task, prompt, os.environ["PRIVATE_KEY"]))
