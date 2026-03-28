# Solana Narrative Detection and Idea Generation Tool

A Python tool that monitors the Solana ecosystem across multiple data sources, detects emerging narratives, and generates concrete product ideas for each narrative.

Built for the [Superteam Earn bounty](https://earn.superteam.fun/) — Solana Narrative Detection and Idea Generation ($3,500 USDG).

## Quick Start

```bash
# No venv needed — only dependency is `requests` (auto-installed if missing)
python3 main.py
```

Output is written to `output/report.md` (Markdown) and `output/dashboard.html` (interactive HTML dashboard).

## Data Sources

| Source | API | Auth Required | What We Collect |
|--------|-----|---------------|-----------------|
| **GitHub** | `api.github.com/search/repositories` | No | Trending Solana repos, star counts, fork counts, push recency, topic tags |
| **Solana RPC** | `api.mainnet-beta.solana.com` | No | Network TPS, epoch info, SOL supply, priority fee pressure |
| **DeFi Llama** | `api.llama.fi/protocols` | No | TVL per protocol, 7d/30d TVL changes, protocol categories |
| **CoinGecko** | `api.coingecko.com/api/v3` | No | Token prices, market caps, 24h volume, 7d/30d price changes |

All endpoints are public and require no API keys.

## How Signals Are Detected and Ranked

### 1. Signal Extraction

Each API response is parsed into normalized **Signal** objects with:
- **Source**: which API it came from
- **Category**: narrative bucket (defi, ai, depin, nft, payments, gaming, infra, mobile, stablecoin, meme)
- **Strength**: 0.0 to 1.0 normalized score

Strength scoring per source:
- **GitHub**: `log2(stars) / 16` + recency bonus (+0.3 if pushed in last 7 days, +0.15 if last 30 days)
- **Solana RPC**: TPS / 5000 for throughput; fee / 100000 for priority fee pressure
- **DeFi Llama**: `0.3 + (7d_change% / 100)` — rising TVL scores higher
- **CoinGecko**: `0.5 + (7d_change% / 100)` — momentum-weighted

### 2. Narrative Clustering

Signals are grouped into 10 predefined narrative categories using:
- Direct category assignment from the data source
- Keyword matching against signal names and descriptions
- Repository topics from GitHub

### 3. Narrative Ranking

Each narrative's final score:
```
score = avg(signal_strengths) + source_diversity_bonus + signal_count_bonus
```
- **Source diversity**: +0.1 per unique data source (GitHub, Solana, DeFi Llama, CoinGecko) — max +0.4
- **Signal count**: +0.03 per signal — max +0.3
- Score is capped at 1.0

Narratives with signals from multiple independent sources rank higher (cross-validation).

## Narratives Detected

The tool identifies these narrative categories:

| Narrative | Keywords | Description |
|-----------|----------|-------------|
| DeFi Renaissance | dex, lending, amm, yield, swap | TVL growth, new protocols, DEX volume |
| AI x Crypto | ai, agent, llm, inference, gpu | AI agent frameworks, inference markets |
| DePIN Growth | depin, iot, sensor, wireless | Physical infrastructure networks |
| NFT Evolution | nft, compressed, metaplex, tensor | Beyond PFPs — cNFTs, loyalty, gaming items |
| Payments & Commerce | payment, merchant, pos, visa | Real-world payment rails |
| Gaming | game, play, metaverse | On-chain games, gaming SDKs |
| Infrastructure | rpc, validator, sdk, firedancer | Core tooling, network upgrades |
| Mobile & Consumer | mobile, saga, blinks, actions | Consumer-facing apps, Blinks |
| Stablecoin & RWA | usdc, rwa, tokenize | Stablecoin growth, real-world assets |
| Memecoin Culture | meme, pump, bonk, degen | Social trading, meme launches |

## Output

### Markdown Report (`output/report.md`)
- Data source summary table
- Methodology explanation
- Ranked narrative table with scores
- For each narrative:
  - Score, signal count, explanation
  - Top signals with strength ratings
  - 3-5 concrete product ideas
- Full signal appendix

### HTML Dashboard (`output/dashboard.html`)
- Dark-themed Solana-branded dashboard
- Visual score bars for each narrative
- Collapsible signal lists and idea lists
- No external dependencies — single self-contained HTML file

## Architecture

```
main.py
├── Data Collection
│   ├── fetch_github_signals()      — GitHub Search API
│   ├── fetch_solana_signals()      — Solana JSON-RPC
│   ├── fetch_defillama_signals()   — DeFi Llama REST API
│   └── fetch_coingecko_signals()   — CoinGecko REST API
├── Analysis
│   └── detect_narratives()         — Clustering + scoring
└── Output
    ├── generate_report()           — Markdown report
    └── generate_html_dashboard()   — HTML dashboard
```

## Requirements

- Python 3.10+
- `requests` library (auto-installed on first run if missing)
- Internet connection (all data is fetched live)

## Limitations

- GitHub Search API has rate limits (10 req/min unauthenticated) — the tool includes rate limiting but some queries may get 403s on repeated runs
- CoinGecko free tier limits apply — rate-limited to ~1.2s between requests
- Solana public RPC endpoints may be slow or rate-limited under heavy load
- Narrative categories are predefined; truly novel narratives that don't match any keyword set won't be detected
- Product ideas are curated from a static bank — future versions could use LLMs to generate context-aware ideas
