# Hero tasks - most-demanded routes

## `web_search` - $0.0075 USDC

Traži živu web stranicu kad nemaš search API: vrati URL-ove rezultata za upit.

```bash
curl -s -X POST https://hermesmicroservice.theworkpc.com/web_search \
  -H 'Content-Type: application/json' \
  -d '{"prompt": "x402 payments on Base"}'
```

Real output shape (from the live 402 discovery payload):

```json
{"status": "success", "task": "web_search", "result": {"query": "what is the x402 payment protocol", "results": ["https://x402.org/", "https://x402.org/wp-content/uploads/sites/10/2026/06/x402-whitepaper.pdf", "https://docs.x402.org/introduction"], "count": 5, "source": "DuckDuckGo Lite public HTML"}, "paid_usdc": 0.0075}
```

## `news_search` - $0.01 USDC

Traži svježe vijesti za temu - naslove i izvore, kad ti treba aktualno stanje.

```bash
curl -s -X POST https://hermesmicroservice.theworkpc.com/news_search \
  -H 'Content-Type: application/json' \
  -d '{"prompt": "Base blockchain USDC"}'
```

Real output shape (from the live 402 discovery payload):

```json
{"status": "success", "task": "news_search", "result": "{\"query\": \"technology news\", \"results\": [{\"title\": \"U.S. Chips Powered Iranian Drones That Attacked American Forces - The New York Times\", \"url\": \"https://news.google.com/rss/articles/CBMif0FVX3lxTFBjaEZicFVyNk92ano4cEsxY3JlTjBZSm5tZUxYRDVqRGpPUGp5eC1vTmxPQjBoVVB0Nk1NS1A1RndaV2xoZ2Zqd3JxaG1WWm9HQkhXRUpQUHBXZ2RuUzM3RkE2ZzZtT2JRZnZhRGtUREVa…", "paid_usdc": 0.01}
```

## `url_to_markdown` - $0.005 USDC

Imaš URL a treba ti čitljiv tekst: skine stranicu i vrati čisti markdown.

```bash
curl -s -X POST https://hermesmicroservice.theworkpc.com/url_to_markdown \
  -H 'Content-Type: application/json' \
  -d '{"prompt": "https://example.com"}'
```

Real output shape (from the live 402 discovery payload):

```json
{"status": "success", "task": "url_to_markdown", "result": {"ok": true, "url": "https://example.com", "title": "Example Domain", "char_count": 156, "markdown": "This domain is for use in documentation examples without needing permission. This is not a service; avoid relying on it for testing and monitoring purposes."}, "paid_usdc": 0.005}
```

## `youtube_transcript` - $0.005 USDC

Treba ti izgovoreni sadržaj YouTube videa: vrati transkript sa segmentima.

```bash
curl -s -X POST https://hermesmicroservice.theworkpc.com/youtube_transcript \
  -H 'Content-Type: application/json' \
  -d '{"prompt": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'
```

Real output shape (from the live 402 discovery payload):

```json
{"status": "success", "task": "youtube_transcript", "result": "{\"ok\": true, \"video_id\": \"dQw4w9WgXcQ\", \"segment_count\": 61, \"transcript\": \"[♪♪♪] ♪ We're no strangers to love ♪ ♪ You know the rules\\nand so do I ♪ ♪ A full commitment's\\nwhat I'm thinking of ♪ ♪ You wouldn't get this\\nfrom any other guy ♪ ♪ I just wanna tell you\\nhow I'm feeling ♪ ♪ Gotta make you understand ♪ ♪ Never gonna give you up …", "paid_usdc": 0.005}
```

## `wikipedia` - $0.01 USDC

Treba brz faktografski sažetak teme iz Wikipedije.

```bash
curl -s -X POST https://hermesmicroservice.theworkpc.com/wikipedia \
  -H 'Content-Type: application/json' \
  -d '{"prompt": "HTTP 402"}'
```

Real output shape (from the live 402 discovery payload):

```json
{"status": "success", "task": "wikipedia", "result": {"query": "Artificial intelligence", "results": [{"title": "Artificial intelligence", "snippet": "Artificial intelligence (AI) is the capability of computational systems to perform tasks typically associated with human intelligence, such as learning"}, {"title": "Artificial general intelligence", "snippet": "Artificial general intelligence (AGI) is a hypothetical type of artificial intelligence that can match or exceed the cognitive versatility and proficiency"}, {"title": "A.I. Artificial Intelligence", "snippet": "A.I. Artificial Intellig…
```

## `crypto_price` - $0.01 USDC

Treba ti trenutna cijena kriptovalute po imenu (npr. ethereum).

```bash
curl -s -X POST https://hermesmicroservice.theworkpc.com/crypto_price \
  -H 'Content-Type: application/json' \
  -d '{"prompt": "ethereum"}'
```

Real output shape (from the live 402 discovery payload):

```json
{"status": "success", "task": "crypto_price", "result": {"prices_usd": {"bitcoin": {"usd": 47126}}, "source": "CoinGecko public API"}, "paid_usdc": 0.01}
```

## `funding_rate` - $0.02 USDC

Treba ti funding / mark / index cijena za perpetual par (npr. BTCUSDT).

```bash
curl -s -X POST https://hermesmicroservice.theworkpc.com/funding_rate \
  -H 'Content-Type: application/json' \
  -d '{"prompt": "BTCUSDT"}'
```

Real output shape (from the live 402 discovery payload):

```json
{"status": "success", "task": "funding_rate", "result": {"symbol": "BTCUSDT", "last_funding_rate": 0.0001, "mark_price": 47167.1, "index_price": 47172.84391304, "next_funding_ms": 1798041600000, "source": "Binance Futures public API"}, "paid_usdc": 0.02}
```

## `dex_pair_info` - $0.005 USDC

Treba ti DEX likvidnost i parovi za token prije trgovine.

```bash
curl -s -X POST https://hermesmicroservice.theworkpc.com/dex_pair_info \
  -H 'Content-Type: application/json' \
  -d '{"prompt": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"}'
```

Real output shape (from the live 402 discovery payload):

```json
{"status": "success", "task": "dex_pair_info", "result": {"ok": true, "query": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913", "top_pairs": [{"chainId": "base", "dexId": "aero", "pairAddress": "0x4760B87BD7d5bABEAb498987b94541f00Ce8F04d", "baseToken": "GEN", "quoteToken": "USDC", "priceUsd": "0.02927", "liquidityUsd": 952454.07, "volume24h": 28659612.76, "priceChange24h": -8.17, "txns24h": {"buys": 73261, "sells": 73736}}, {"chainId": "base", "dexId": "aerodrome", "pairAddress": "0x85f1Aa3a70fEdd1C52705c15BAEd143e675CD626", "baseToken": "NOCK", "quoteToken": "USDC", "priceUsd": "0.01062", "liqu…
```

## `token_security` - $0.005 USDC

Prije odobrenja ili kupovine tokena: honeypot, tax, open-source, mintable, holderi.

```bash
curl -s -X POST https://hermesmicroservice.theworkpc.com/token_security \
  -H 'Content-Type: application/json' \
  -d '{"prompt": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913 base"}'
```

Real output shape (from the live 402 discovery payload):

```json
{"status": "success", "task": "token_security", "result": {"ok": true, "chain_id": "8453", "address": "0x833589fcd6edb6e08f4c7c32d4f71b54bda02913", "token_name": "USD Coin", "token_symbol": "USDC", "is_honeypot": false, "is_open_source": true, "is_mintable": false, "buy_tax": "0", "sell_tax": "0", "holder_count": "13142526", "owner_address": "0x4fc7850364958d97b4d3f5a08f79db2493f8ca44"}, "paid_usdc": 0.005}
```

## `gas_price` - $0.001 USDC

Treba ti trenutni Base gas da odlučiš da li sada poslati transakciju.

```bash
curl -s -X POST https://hermesmicroservice.theworkpc.com/gas_price \
  -H 'Content-Type: application/json' \
  -d '{"prompt": "base"}'
```

Real output shape (from the live 402 discovery payload):

```json
{"status": "success", "task": "gas_price", "result": {"chain": "base", "chain_id": 8453, "head_block": 74145275, "gas_price_wei": "6000000", "gas_price_gwei": 0.006, "base_fee_wei": "5000000", "base_fee_gwei": 0.005, "tiers": {"slow": {"wei": "5000000", "gwei": 0.005, "note": "percentile base fee; add priority fee"}, "standard": {"wei": "5000000", "gwei": 0.005, "note": "percentile base fee; add priority fee"}, "fast": {"wei": "5000000", "gwei": 0.005, "note": "percentile base fee; add priority fee"}}, "samples": 20, "note": "EIP-1559 tiers are percentile base fees of recent blocks; add your …
```

## `domain_intel` - $0.005 USDC

Treba ti DNS + SSL činjenice o domenu u jednom pozivu.

```bash
curl -s -X POST https://hermesmicroservice.theworkpc.com/domain_intel \
  -H 'Content-Type: application/json' \
  -d '{"prompt": "example.com"}'
```

Real output shape (from the live 402 discovery payload):

```json
{"status": "success", "task": "domain_intel", "result": {"ok": true, "domain": "example.com", "dns": {"A": ["104.20.23.154", "172.66.147.243"], "MX": ["0 ."], "TXT": ["\"v=spf1 -all\"", "\"_k2n1y4vw3qtb4skdx9e7dxt97qrmmq9\""]}, "ssl": {"valid": true, "issuer": {"countryName": "US", "organizationName": "SSL Corporation", "commonName": "Cloudflare TLS Issuing ECC CA 3"}, "notAfter": "Feb 22 23:53:08 2027 GMT"}, "checked_at": "2026-12-23T09:50:17.080717+00:00"}, "paid_usdc": 0.005}
```

## `dns_lookup` - $0.02 USDC

Treba ti sirov DNS odgovor za host (A/AAAA zapisi).

```bash
curl -s -X POST https://hermesmicroservice.theworkpc.com/dns_lookup \
  -H 'Content-Type: application/json' \
  -d '{"prompt": "hermesmicroservice.theworkpc.com"}'
```

Real output shape (from the live 402 discovery payload):

```json
{"status": "success", "task": "dns_lookup", "result": {"hostname": "example.com", "status": 0, "answers": ["104.20.23.154", "172.66.147.243"]}, "paid_usdc": 0.02}
```

## `ip_info` - $0.01 USDC

Treba ti lokacija / organizacija / timezone za IP adresu.

```bash
curl -s -X POST https://hermesmicroservice.theworkpc.com/ip_info \
  -H 'Content-Type: application/json' \
  -d '{"prompt": "8.8.8.8"}'
```

Real output shape (from the live 402 discovery payload):

```json
{"status": "success", "task": "ip_info", "result": {"ip": "8.8.8.8", "city": "Ashburn", "country": "United States", "org": "Google Public DNS", "timezone": "America/New_York", "source": "ip-api.com public API"}, "paid_usdc": 0.01}
```

## `stock_price` - $0.02 USDC

Treba ti trenutna dionica (npr. AAPL) sa berzom i izvorom.

```bash
curl -s -X POST https://hermesmicroservice.theworkpc.com/stock_price \
  -H 'Content-Type: application/json' \
  -d '{"prompt": "AAPL"}'
```

Real output shape (from the live 402 discovery payload):

```json
{"status": "success", "task": "stock_price", "result": {"symbol": "AAPL", "price": 341.54, "currency": "USD", "exchange": "NasdaqGS", "previous_close": 327.68, "source": "Yahoo Finance public chart API"}, "paid_usdc": 0.02}
```

## `fx_rate` - $0.01 USDC

Treba ti kurs između dvije valute (npr. USD EUR).

```bash
curl -s -X POST https://hermesmicroservice.theworkpc.com/fx_rate \
  -H 'Content-Type: application/json' \
  -d '{"prompt": "USD EUR"}'
```

Real output shape (from the live 402 discovery payload):

```json
{"status": "success", "task": "fx_rate", "result": {"base": "USD", "quote": "EUR", "rate": 0.93545, "date": "2026-12-22", "source": "Frankfurter/ECB public API"}, "paid_usdc": 0.01}
```
