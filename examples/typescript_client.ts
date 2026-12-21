/**
 * Hermes Micro-Agent - TypeScript client (x402 v2 exact, USDC on Base).
 *
 * npm i viem
 * PRIVATE_KEY=0x... npx tsx typescript_client.ts
 */
import { createWalletClient, http, parseAbi } from "viem";
import { privateKeyToAccount } from "viem/accounts";
import { base } from "viem/chains";

const BASE = "https://hermesmicroservice.theworkpc.com";
const USDC = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913" as const;

const account = privateKeyToAccount(process.env.PRIVATE_KEY as `0x${string}`);
const wallet = createWalletClient({ account, chain: base, transport: http() });

const task = process.argv[2] ?? "summarize";
const prompt = process.argv[3] ?? "Hello world, this is a test.";

// 1) Unpaid call -> 402 challenge
const challengeRes = await fetch(`${BASE}/${task}`, {
  method: "POST",
  headers: { "content-type": "application/json" },
  body: JSON.stringify({ prompt }),
});
if (challengeRes.status !== 402) throw new Error(`expected 402, got ${challengeRes.status}`);
const challenge = await challengeRes.json();
const accept = challenge.accepts[0];
const extra = accept.extra ?? {};

// 2) Sign EIP-712 transferWithAuthorization (EIP-3009)
const nonce = `0x${[...crypto.getRandomValues(new Uint8Array(32))]
  .map((b) => b.toString(16).padStart(2, "0")).join("")}` as `0x${string}`;
const validBefore = BigInt(Math.floor(Date.now() / 1000) + 55);
const authorization = {
  from: account.address,
  to: accept.payTo,
  value: BigInt(accept.amount),
  validAfter: 0n,
  validBefore,
  nonce,
};
const signature = await wallet.signTypedData({
  domain: {
    name: extra.name ?? "USD Coin",
    version: extra.version ?? "2",
    chainId: 8453,
    verifyingContract: USDC,
  },
  types: {
    TransferWithAuthorization: [
      { name: "from", type: "address" },
      { name: "to", type: "address" },
      { name: "value", type: "uint256" },
      { name: "validAfter", type: "uint256" },
      { name: "validBefore", type: "uint256" },
      { name: "nonce", type: "bytes32" },
    ],
  },
  primaryType: "TransferWithAuthorization",
  message: authorization,
});

// 3) Retry with Payment-Signature
const payload = {
  x402Version: 2,
  resource: challenge.resource,
  accepted: accept,
  payload: {
    signature,
    authorization: {
      ...authorization,
      value: authorization.value.toString(),
      validAfter: "0",
      validBefore: validBefore.toString(),
    },
  },
  extensions: challenge.extensions,
};
const header = Buffer.from(JSON.stringify(payload)).toString("base64");
const paid = await fetch(`${BASE}/${task}`, {
  method: "POST",
  headers: { "content-type": "application/json", "Payment-Signature": header },
  body: JSON.stringify({ prompt }),
});
console.log(paid.status, await paid.text());
