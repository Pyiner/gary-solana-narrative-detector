#!/usr/bin/env python3
"""
Solana Narrative Detection and Idea Generation Tool
====================================================
Monitors Solana ecosystem signals across multiple dimensions:
- GitHub: trending repos, commit velocity, star growth
- Solana RPC: program activity, transaction volume
- DeFi Llama: TVL trends by protocol and category
- CoinGecko: token price/volume trends in Solana ecosystem

Identifies emerging or accelerating narratives and generates
concrete product ideas for each.
"""

import json
import time
import datetime
import os
import sys
import math
from dataclasses import dataclass, field
from collections import defaultdict
from typing import Optional
from pathlib import Path

# ---------------------------------------------------------------------------
# We only use stdlib + requests.  Install requests if missing.
# ---------------------------------------------------------------------------
try:
    import requests
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "requests"])
    import requests

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
SOLANA_RPC = "https://api.mainnet-beta.solana.com"
GITHUB_API = "https://api.github.com"
DEFILLAMA_API = "https://api.llama.fi"
COINGECKO_API = "https://api.coingecko.com/api/v3"

OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

SESSION = requests.Session()
SESSION.headers.update({"User-Agent": "SolanaNarrativeTool/1.0"})

# Rate-limit helper
_last_request_time = 0.0

def _rate_limit(min_gap: float = 1.2):
    """Ensure at least min_gap seconds between requests (for CoinGecko etc.)."""
    global _last_request_time
    elapsed = time.time() - _last_request_time
    if elapsed < min_gap:
        time.sleep(min_gap - elapsed)
    _last_request_time = time.time()

def safe_get(url: str, params: dict | None = None, timeout: int = 20, rate_limit: float = 0.0) -> Optional[requests.Response]:
    """GET with error handling and optional rate limiting."""
    if rate_limit > 0:
        _rate_limit(rate_limit)
    try:
        r = SESSION.get(url, params=params, timeout=timeout)
        if r.status_code == 200:
            return r
        print(f"  [WARN] {url} returned {r.status_code}")
        return None
    except Exception as e:
        print(f"  [ERR] {url}: {e}")
        return None

def safe_json(url: str, params: dict | None = None, timeout: int = 20, rate_limit: float = 0.0):
    r = safe_get(url, params=params, timeout=timeout, rate_limit=rate_limit)
    if r is None:
        return None
    try:
        return r.json()
    except Exception:
        return None

# ---------------------------------------------------------------------------
# Data classes
# ---------------------------------------------------------------------------
@dataclass
class Signal:
    source: str       # github | solana | defillama | coingecko
    category: str     # e.g. "depin", "ai", "defi", "gaming"
    name: str         # human label
    strength: float   # 0-1 normalised score
    detail: str       # one-liner explanation
    raw: dict = field(default_factory=dict)

@dataclass
class Narrative:
    slug: str
    title: str
    explanation: str
    signals: list[Signal]
    score: float = 0.0
    ideas: list[str] = field(default_factory=list)

# ---------------------------------------------------------------------------
# 1. GitHub Data Collection
# ---------------------------------------------------------------------------
SOLANA_SEARCH_QUERIES = [
    "solana language:rust",
    "solana language:typescript",
    "anchor solana",
    "solana depin",
    "solana ai agent",
    "solana blinks",
    "solana compressed nft",
    "solana token-extensions",
    "solana defi",
    "solana payments",
    "solana gaming",
    "solana mobile",
]

def fetch_github_signals() -> list[Signal]:
    """Search GitHub for trending Solana-related repos."""
    print("[GitHub] Fetching trending Solana repos...")
    signals: list[Signal] = []
    seen_repos = set()

    for query in SOLANA_SEARCH_QUERIES:
        data = safe_json(
            f"{GITHUB_API}/search/repositories",
            params={
                "q": f"{query} pushed:>{_days_ago(30)}",
                "sort": "stars",
                "order": "desc",
                "per_page": 10,
            },
            rate_limit=1.5,
        )
        if not data or "items" not in data:
            continue

        for repo in data["items"]:
            full_name = repo["full_name"]
            if full_name in seen_repos:
                continue
            seen_repos.add(full_name)

            stars = repo.get("stargazers_count", 0)
            forks = repo.get("forks_count", 0)
            updated = repo.get("pushed_at", "")
            description = (repo.get("description") or "")[:120]
            topics = repo.get("topics", [])

            # Derive category from topics / query
            category = _categorize_repo(query, topics, description)

            # Strength: log-scaled stars + recency bonus
            recency_bonus = 0.3 if _is_recent(updated, 7) else (0.15 if _is_recent(updated, 30) else 0.0)
            strength = min(1.0, (math.log2(max(stars, 1)) / 16) + recency_bonus)

            signals.append(Signal(
                source="github",
                category=category,
                name=full_name,
                strength=strength,
                detail=f"{stars} stars, {forks} forks — {description}",
                raw={"stars": stars, "forks": forks, "topics": topics, "updated": updated},
            ))

    print(f"  Found {len(signals)} GitHub signals across {len(set(s.category for s in signals))} categories")
    return signals

# ---------------------------------------------------------------------------
# 2. Solana RPC: recent program activity
# ---------------------------------------------------------------------------
NOTABLE_PROGRAMS = {
    "JUP6LkbZbjS1jKKwapdHNy74zcZ3tLUZoi5QNyVTaV4": ("Jupiter", "defi"),
    "whirLbMiicVdio4qvUfM5KAg6Ct8VwpYzGff3uctyCc": ("Orca Whirlpools", "defi"),
    "675kPX9MHTjS2zt1qfr1NYHuzeLXfQM9H24wFSUt1Mp8": ("Raydium AMM", "defi"),
    "CAMMCzo5YL8w4VFF8KVHrK22GGUsp5VTaW7grrKgrWqK": ("Raydium CLMM", "defi"),
    "metaqbxxUerdq28cj1RbAWkYQm3ybzjb6a8bt518x1s": ("Metaplex", "nft"),
    "TSWAPaqyCSx2KABk68Shruf4rp7CxcNi8hAsbdwmHbN": ("Tensor Swap", "nft"),
    "PhoeNiXZ8ByJGLkxNfZRnkUfjvmuYqLR89jjFHGqdXY": ("Phoenix DEX", "defi"),
    "DRiFTpy3EGEhU6NiGRBQVhfMCBKsZFoEJBnEEFPSHFMc": ("Drift Protocol", "defi"),
    "MarBmsSgKXdrN1egZf5sqe1TMai9K1rChYNDJgjq7aD": ("Marinade", "defi"),
    "11111111111111111111111111111111": ("System Program", "infra"),
    "ComputeBudget111111111111111111111111111111": ("Compute Budget", "infra"),
    "noopb9bkMVfRPU8AsBRbE8yQMkHQcmEaxmQhsFxnCv2": ("Noop (compression)", "compression"),
    "cmtDvXumGCrqC1Age74AVPhSRVXJMd8PJS91L8KbNCK": ("SPL Account Compression", "compression"),
}

def fetch_solana_signals() -> list[Signal]:
    """Query Solana RPC for recent slot info and performance samples."""
    print("[Solana RPC] Fetching network activity...")
    signals: list[Signal] = []

    # Get recent performance samples (tx throughput)
    perf = _rpc_call("getRecentPerformanceSamples", [5])
    if perf:
        avg_tps = sum(s["numTransactions"] / max(s["samplePeriodSecs"], 1) for s in perf) / len(perf)
        signals.append(Signal(
            source="solana",
            category="infra",
            name="Network TPS",
            strength=min(1.0, avg_tps / 5000),
            detail=f"Average TPS (last 5 samples): {avg_tps:.0f}",
            raw={"avg_tps": avg_tps},
        ))

    # Get epoch info for network health
    epoch = _rpc_call("getEpochInfo")
    if epoch:
        pct_complete = (epoch.get("slotIndex", 0) / max(epoch.get("slotsInEpoch", 1), 1)) * 100
        signals.append(Signal(
            source="solana",
            category="infra",
            name="Epoch Progress",
            strength=0.5,
            detail=f"Epoch {epoch.get('epoch', '?')}, {pct_complete:.1f}% complete, absolute slot {epoch.get('absoluteSlot', '?')}",
            raw=epoch,
        ))

    # Supply info
    supply = _rpc_call("getSupply")
    if supply and "value" in supply:
        total = supply["value"]["total"] / 1e9
        circulating = supply["value"]["circulating"] / 1e9
        signals.append(Signal(
            source="solana",
            category="infra",
            name="SOL Supply",
            strength=0.4,
            detail=f"Circulating: {circulating:,.0f} SOL / Total: {total:,.0f} SOL",
            raw={"total": total, "circulating": circulating},
        ))

    # Check vote vs non-vote recent transaction ratio via getRecentPrioritizationFees
    fees = _rpc_call("getRecentPrioritizationFees")
    if fees and len(fees) > 0:
        avg_fee = sum(f.get("prioritizationFee", 0) for f in fees) / len(fees)
        max_fee = max(f.get("prioritizationFee", 0) for f in fees)
        strength = min(1.0, avg_fee / 100000) if avg_fee > 0 else 0.1
        signals.append(Signal(
            source="solana",
            category="infra",
            name="Priority Fee Pressure",
            strength=strength,
            detail=f"Avg priority fee: {avg_fee:.0f} micro-lamports, max: {max_fee:.0f}",
            raw={"avg_fee": avg_fee, "max_fee": max_fee},
        ))

    print(f"  Found {len(signals)} Solana RPC signals")
    return signals

def _rpc_call(method: str, params=None):
    payload = {"jsonrpc": "2.0", "id": 1, "method": method}
    if params is not None:
        payload["params"] = params
    try:
        r = SESSION.post(SOLANA_RPC, json=payload, timeout=15)
        data = r.json()
        return data.get("result")
    except Exception as e:
        print(f"  [ERR] RPC {method}: {e}")
        return None

# ---------------------------------------------------------------------------
# 3. DeFi Llama: TVL trends
# ---------------------------------------------------------------------------
def fetch_defillama_signals() -> list[Signal]:
    """Fetch Solana protocol TVL data from DeFi Llama."""
    print("[DeFi Llama] Fetching Solana TVL data...")
    signals: list[Signal] = []

    # Get all protocols and filter for Solana
    data = safe_json(f"{DEFILLAMA_API}/protocols", timeout=30)
    if not data:
        print("  Failed to fetch DeFi Llama protocols")
        return signals

    solana_protocols = [
        p for p in data
        if isinstance(p.get("chains"), list) and "Solana" in p.get("chains", [])
    ]
    solana_protocols.sort(key=lambda p: p.get("tvl", 0) or 0, reverse=True)

    # Categorize and score top protocols
    total_sol_tvl = sum(p.get("tvl", 0) or 0 for p in solana_protocols)
    signals.append(Signal(
        source="defillama",
        category="defi",
        name="Total Solana TVL",
        strength=min(1.0, total_sol_tvl / 20_000_000_000),
        detail=f"${total_sol_tvl / 1e9:.2f}B total TVL across {len(solana_protocols)} protocols",
        raw={"tvl": total_sol_tvl, "protocol_count": len(solana_protocols)},
    ))

    # Analyze top 30 protocols for category trends
    category_tvl: dict[str, float] = defaultdict(float)
    category_change: dict[str, list[float]] = defaultdict(list)
    top_movers: list[dict] = []

    for p in solana_protocols[:30]:
        tvl = p.get("tvl", 0) or 0
        change_1d = p.get("change_1d", 0) or 0
        change_7d = p.get("change_7d", 0) or 0
        change_1m = p.get("change_1m", 0) or 0
        cat = (p.get("category") or "other").lower()

        # Normalize categories
        cat_mapped = _map_defi_category(cat)
        category_tvl[cat_mapped] += tvl
        if change_7d != 0:
            category_change[cat_mapped].append(change_7d)

        if abs(change_7d) > 5 and tvl > 1_000_000:
            top_movers.append({
                "name": p.get("name", "?"),
                "tvl": tvl,
                "change_7d": change_7d,
                "change_1m": change_1m,
                "category": cat_mapped,
            })

    # Create signals for each category
    for cat, tvl in sorted(category_tvl.items(), key=lambda x: x[1], reverse=True)[:8]:
        changes = category_change.get(cat, [])
        avg_change = sum(changes) / len(changes) if changes else 0
        strength = min(1.0, max(0.0, 0.3 + (avg_change / 100)))

        signals.append(Signal(
            source="defillama",
            category=cat,
            name=f"Solana {cat.upper()} TVL",
            strength=strength,
            detail=f"${tvl / 1e6:.1f}M TVL, avg 7d change: {avg_change:+.1f}%",
            raw={"tvl": tvl, "avg_change_7d": avg_change},
        ))

    # Top movers
    top_movers.sort(key=lambda m: abs(m["change_7d"]), reverse=True)
    for m in top_movers[:5]:
        direction = "growing" if m["change_7d"] > 0 else "shrinking"
        signals.append(Signal(
            source="defillama",
            category=m["category"],
            name=f"{m['name']} ({direction})",
            strength=min(1.0, abs(m["change_7d"]) / 50),
            detail=f"TVL ${m['tvl']/1e6:.1f}M, 7d: {m['change_7d']:+.1f}%, 30d: {m['change_1m']:+.1f}%",
            raw=m,
        ))

    print(f"  Found {len(signals)} DeFi Llama signals")
    return signals

# ---------------------------------------------------------------------------
# 4. CoinGecko: Solana ecosystem token trends
# ---------------------------------------------------------------------------
def fetch_coingecko_signals() -> list[Signal]:
    """Fetch Solana ecosystem token data from CoinGecko."""
    print("[CoinGecko] Fetching Solana ecosystem tokens...")
    signals: list[Signal] = []

    # Get Solana ecosystem tokens
    data = safe_json(
        f"{COINGECKO_API}/coins/markets",
        params={
            "vs_currency": "usd",
            "category": "solana-ecosystem",
            "order": "market_cap_desc",
            "per_page": 50,
            "page": 1,
            "sparkline": "false",
            "price_change_percentage": "7d,30d",
        },
        rate_limit=2.0,
        timeout=20,
    )
    if not data:
        # Try alternative: just get SOL data
        print("  CoinGecko category request failed, trying individual lookup...")
        sol_data = safe_json(
            f"{COINGECKO_API}/coins/solana",
            params={"localization": "false", "tickers": "false", "community_data": "true", "developer_data": "true"},
            rate_limit=2.0,
        )
        if sol_data:
            market = sol_data.get("market_data", {})
            price = market.get("current_price", {}).get("usd", 0)
            change_7d = market.get("price_change_percentage_7d", 0) or 0
            change_30d = market.get("price_change_percentage_30d", 0) or 0
            mcap = market.get("market_cap", {}).get("usd", 0)
            dev = sol_data.get("developer_data", {})

            signals.append(Signal(
                source="coingecko",
                category="sol",
                name="SOL Price Action",
                strength=min(1.0, max(0.0, 0.5 + change_7d / 100)),
                detail=f"SOL ${price:.2f}, 7d: {change_7d:+.1f}%, 30d: {change_30d:+.1f}%, MCap: ${mcap/1e9:.1f}B",
                raw={"price": price, "change_7d": change_7d, "change_30d": change_30d},
            ))
            if dev:
                commits_4w = dev.get("commit_count_4_weeks", 0) or 0
                signals.append(Signal(
                    source="coingecko",
                    category="infra",
                    name="Solana Core Dev Activity",
                    strength=min(1.0, commits_4w / 500),
                    detail=f"{commits_4w} commits in last 4 weeks across Solana repos",
                    raw=dev,
                ))
        return signals

    # Process ecosystem tokens
    gainers_7d = []
    volume_leaders = []

    for token in data:
        name = token.get("name", "?")
        symbol = token.get("symbol", "?").upper()
        price = token.get("current_price", 0) or 0
        mcap = token.get("market_cap", 0) or 0
        volume = token.get("total_volume", 0) or 0
        change_24h = token.get("price_change_percentage_24h", 0) or 0
        change_7d = token.get("price_change_percentage_7d_in_currency", 0) or 0
        change_30d = token.get("price_change_percentage_30d_in_currency", 0) or 0

        if mcap > 10_000_000:  # Only tokens with >$10M mcap
            gainers_7d.append({
                "name": name, "symbol": symbol, "price": price,
                "mcap": mcap, "volume": volume,
                "change_7d": change_7d, "change_30d": change_30d,
            })
            if volume > 50_000_000:
                volume_leaders.append({
                    "name": name, "symbol": symbol, "volume": volume, "mcap": mcap,
                })

    # Overall SOL ecosystem signal
    total_mcap = sum(t.get("market_cap", 0) or 0 for t in data)
    signals.append(Signal(
        source="coingecko",
        category="sol",
        name="Solana Ecosystem Market Cap",
        strength=min(1.0, total_mcap / 200_000_000_000),
        detail=f"Top 50 Solana tokens: ${total_mcap/1e9:.1f}B combined market cap",
        raw={"total_mcap": total_mcap, "token_count": len(data)},
    ))

    # Top gainers signal
    gainers_7d.sort(key=lambda t: t["change_7d"], reverse=True)
    for t in gainers_7d[:5]:
        cat = _categorize_token(t["name"], t["symbol"])
        signals.append(Signal(
            source="coingecko",
            category=cat,
            name=f"{t['symbol']} momentum",
            strength=min(1.0, max(0.0, 0.3 + t["change_7d"] / 100)),
            detail=f"{t['name']} (${t['symbol']}): ${t['price']:.4f}, 7d: {t['change_7d']:+.1f}%, MCap: ${t['mcap']/1e6:.0f}M",
            raw=t,
        ))

    # Volume signal
    if volume_leaders:
        vol_str = ", ".join(f"{v['symbol']}" for v in volume_leaders[:5])
        signals.append(Signal(
            source="coingecko",
            category="defi",
            name="High Volume Tokens",
            strength=0.6,
            detail=f"High-volume Solana tokens: {vol_str}",
            raw={"leaders": volume_leaders[:5]},
        ))

    print(f"  Found {len(signals)} CoinGecko signals")
    return signals

# ---------------------------------------------------------------------------
# Narrative detection engine
# ---------------------------------------------------------------------------
NARRATIVE_DEFINITIONS = {
    "defi": {
        "title": "DeFi Renaissance on Solana",
        "keywords": ["defi", "dex", "lending", "amm", "yield", "swap", "liquidity"],
        "description_template": (
            "Solana DeFi is {trend_word} with {protocol_count} active protocols "
            "and ${tvl_str} in TVL. {momentum_detail}"
        ),
    },
    "ai": {
        "title": "AI x Crypto Convergence",
        "keywords": ["ai", "agent", "llm", "machine learning", "inference", "gpu"],
        "description_template": (
            "AI-crypto integration on Solana is gaining traction with {signal_count} "
            "signals detected. {momentum_detail}"
        ),
    },
    "depin": {
        "title": "DePIN Infrastructure Growth",
        "keywords": ["depin", "iot", "hardware", "sensor", "wireless", "helium", "render", "hivemapper"],
        "description_template": (
            "Decentralized Physical Infrastructure Networks continue expanding "
            "on Solana. {momentum_detail}"
        ),
    },
    "nft": {
        "title": "NFT & Digital Collectibles Evolution",
        "keywords": ["nft", "collectible", "metaplex", "tensor", "compressed", "cnft"],
        "description_template": (
            "The Solana NFT ecosystem is evolving beyond PFPs with compressed NFTs "
            "and new use cases. {momentum_detail}"
        ),
    },
    "payments": {
        "title": "Solana Payments & Commerce",
        "keywords": ["payment", "pay", "commerce", "merchant", "pos", "visa", "shopify"],
        "description_template": (
            "Real-world payment rails on Solana are expanding. {momentum_detail}"
        ),
    },
    "gaming": {
        "title": "On-chain Gaming & Entertainment",
        "keywords": ["gaming", "game", "play", "entertainment", "metaverse"],
        "description_template": (
            "Gaming on Solana is gaining momentum with new titles and infrastructure. "
            "{momentum_detail}"
        ),
    },
    "infra": {
        "title": "Solana Infrastructure & Tooling",
        "keywords": ["infra", "rpc", "validator", "sdk", "tooling", "compression", "fire dancer", "firedancer"],
        "description_template": (
            "Core Solana infrastructure is maturing with {signal_count} signals. "
            "Network is processing {tps} TPS. {momentum_detail}"
        ),
    },
    "mobile": {
        "title": "Solana Mobile & Consumer Apps",
        "keywords": ["mobile", "saga", "blinks", "actions", "consumer", "app"],
        "description_template": (
            "Mobile-first crypto experiences on Solana are expanding. {momentum_detail}"
        ),
    },
    "stablecoin": {
        "title": "Stablecoin & RWA Expansion",
        "keywords": ["stablecoin", "usdc", "usdt", "rwa", "real world", "tokenize"],
        "description_template": (
            "Stablecoins and real-world asset tokenization on Solana are growing. "
            "{momentum_detail}"
        ),
    },
    "meme": {
        "title": "Memecoin & Social Trading Culture",
        "keywords": ["meme", "memecoin", "pump", "bonk", "wen", "degen"],
        "description_template": (
            "Memecoin culture continues to drive transaction volume and user acquisition "
            "on Solana. {momentum_detail}"
        ),
    },
}

IDEA_BANK = {
    "defi": [
        "Intent-based DEX aggregator that uses AI to route complex multi-hop swaps with MEV protection",
        "Solana-native yield optimizer that auto-compounds across Jupiter, Orca, and Raydium with a single vault token",
        "On-chain credit scoring protocol using transaction history to enable undercollateralized lending",
        "Cross-margin portfolio manager that unifies positions across Drift, Phoenix, and Mango into one dashboard",
        "DeFi strategy marketplace where users can copy-trade yield farming strategies with one click",
    ],
    "ai": [
        "Decentralized AI inference marketplace on Solana where GPU providers earn SOL for running models",
        "AI agent framework that lets LLMs autonomously trade, stake, and manage DeFi positions via Solana programs",
        "On-chain model registry and verification system for AI models with provenance tracking",
        "AI-powered wallet copilot that explains transactions, suggests optimizations, and alerts on risks in real time",
        "Solana-native RAG pipeline that indexes on-chain data for natural-language blockchain queries",
    ],
    "depin": [
        "Unified DePIN dashboard aggregating earnings, node health, and coverage maps across Helium, Render, and Hivemapper",
        "DePIN node-as-a-service platform that handles hardware provisioning and staking for non-technical users",
        "Location-verified proof-of-presence protocol for DePIN networks using Solana compressed state",
        "DePIN yield aggregator that lets users stake across multiple networks and auto-rebalance based on APY",
        "Micro-payment rail for DePIN sensor data, letting IoT devices pay per-query on Solana",
    ],
    "nft": [
        "Compressed NFT loyalty program SDK that lets any Shopify merchant issue on-chain rewards at near-zero cost",
        "NFT-gated content platform with streaming payments, using Metaplex for access control",
        "Dynamic NFT generator for gaming where traits evolve based on on-chain activity and gameplay",
        "Cross-chain NFT bridge specifically optimized for Solana compressed NFTs to EVM chains",
        "NFT analytics and rarity tool with real-time Tensor/MagicEden floor tracking and sniper alerts",
    ],
    "payments": [
        "Solana Pay plugin for WooCommerce/Shopify with instant USDC settlement and automatic fiat off-ramp",
        "Tap-to-pay NFC mobile app using Solana Pay for in-person crypto payments with receipt NFTs",
        "Subscription billing protocol on Solana with token-gated recurring payments and cancelation protection",
        "Cross-border remittance app using USDC on Solana with local fiat on/off ramps in emerging markets",
        "Payroll platform that streams salary in USDC on Solana with automatic tax withholding and reporting",
    ],
    "gaming": [
        "Solana game SDK with built-in compressed NFT inventory, session keys, and gasless transactions",
        "On-chain achievement and reputation system that works across multiple Solana games",
        "Tournament platform with escrow-based prize pools and anti-cheat verification on Solana",
        "Game asset marketplace with instant trades using Solana's speed for real-time in-game economies",
        "Idle/clicker game framework where game state lives fully on-chain using Solana's low fees",
    ],
    "infra": [
        "One-click Solana validator deployment tool with monitoring dashboard and auto-updates",
        "Solana program testing framework with mainnet state forking and time-travel debugging",
        "Multi-tenant RPC proxy with usage-based billing, caching, and rate limiting for dApp developers",
        "Solana indexer-as-a-service with GraphQL and real-time WebSocket subscriptions for any program",
        "Developer onboarding platform with interactive Solana tutorials, funded devnet wallets, and code templates",
    ],
    "mobile": [
        "Mobile-first Solana super-app with embedded wallet, dApp browser, and Blinks feed",
        "Location-based Solana Blinks that trigger actions (airdrops, check-ins, payments) at physical locations",
        "Mobile push notification service for on-chain events (whale alerts, governance votes, NFT drops)",
        "Social-feed app where every post is a Blink — shareable, actionable on-chain interactions in a TikTok format",
        "Offline-first Solana mobile wallet that queues transactions and syncs when connectivity resumes",
    ],
    "stablecoin": [
        "Stablecoin yield aggregator that auto-allocates USDC across Solana lending protocols for best risk-adjusted return",
        "RWA tokenization platform for real estate fractional ownership with compliant token-extension tokens",
        "Multi-currency stablecoin wallet with instant FX swaps and local fiat ramps for global users",
        "Invoice factoring protocol using tokenized receivables as collateral for USDC loans",
        "Compliant stablecoin payment gateway with built-in KYC/AML using Solana token extensions (transfer hooks)",
    ],
    "meme": [
        "Memecoin launchpad with built-in bonding curves, liquidity locking, and rug-pull detection scores",
        "Social trading app where you can follow top memecoin traders and auto-mirror their trades",
        "Memecoin index token that tracks top-10 memecoins by volume with auto-rebalancing",
        "Community governance platform specifically for memecoin DAOs with meme-based proposal voting",
        "Memecoin analytics dashboard with real-time holder distribution, whale tracking, and sentiment analysis",
    ],
}

def detect_narratives(all_signals: list[Signal]) -> list[Narrative]:
    """Cluster signals into narratives and rank them."""
    print("\n[Analysis] Detecting narratives...")

    narratives: list[Narrative] = []

    for slug, defn in NARRATIVE_DEFINITIONS.items():
        # Collect signals matching this narrative
        matched = [s for s in all_signals if s.category == slug]

        # Also check for keyword matches in other signals' details
        for s in all_signals:
            if s in matched:
                continue
            detail_lower = s.detail.lower() + " " + s.name.lower()
            if any(kw in detail_lower for kw in defn["keywords"]):
                matched.append(s)

        if not matched:
            continue

        # Score = weighted sum of signal strengths
        score = sum(s.strength for s in matched) / max(len(matched), 1)
        # Bonus for having multiple sources
        sources = set(s.source for s in matched)
        source_bonus = len(sources) * 0.1
        # Bonus for signal count
        count_bonus = min(0.3, len(matched) * 0.03)
        score = min(1.0, score + source_bonus + count_bonus)

        # Build explanation
        momentum_parts = []
        for s in sorted(matched, key=lambda x: x.strength, reverse=True)[:3]:
            momentum_parts.append(s.detail)
        momentum_detail = " | ".join(momentum_parts)

        # Template vars
        tvl_signals = [s for s in matched if "TVL" in s.name]
        tvl_str = "N/A"
        if tvl_signals:
            tvl_val = tvl_signals[0].raw.get("tvl", 0)
            tvl_str = f"{tvl_val/1e9:.2f}B" if tvl_val > 1e9 else f"{tvl_val/1e6:.0f}M"

        tps_signal = [s for s in matched if "TPS" in s.name]
        tps = f"{tps_signal[0].raw.get('avg_tps', 0):.0f}" if tps_signal else "N/A"

        trend_word = "surging" if score > 0.7 else ("growing" if score > 0.4 else "steady")

        explanation = defn["description_template"].format(
            trend_word=trend_word,
            protocol_count=len(matched),
            tvl_str=tvl_str,
            momentum_detail=momentum_detail,
            signal_count=len(matched),
            tps=tps,
        )

        # Get ideas
        ideas = IDEA_BANK.get(slug, [])

        narratives.append(Narrative(
            slug=slug,
            title=defn["title"],
            explanation=explanation,
            signals=matched,
            score=score,
            ideas=ideas[:5],
        ))

    # Sort by score
    narratives.sort(key=lambda n: n.score, reverse=True)
    print(f"  Detected {len(narratives)} active narratives")
    return narratives

# ---------------------------------------------------------------------------
# Report generation
# ---------------------------------------------------------------------------
def generate_report(narratives: list[Narrative], all_signals: list[Signal]) -> str:
    now = datetime.datetime.now(datetime.timezone.utc)
    timestamp = now.strftime("%Y-%m-%d %H:%M UTC")

    lines = []
    lines.append("# Solana Narrative Detection Report")
    lines.append(f"\n**Generated:** {timestamp}")
    lines.append(f"**Total Signals Collected:** {len(all_signals)}")
    lines.append(f"**Narratives Detected:** {len(narratives)}")
    lines.append("")

    # Data sources section
    lines.append("## Data Sources")
    lines.append("")
    sources = defaultdict(int)
    for s in all_signals:
        sources[s.source] += 1
    lines.append("| Source | Signals | What We Collect |")
    lines.append("|--------|---------|-----------------|")
    source_descriptions = {
        "github": "Trending repos, star counts, commit recency, topic tags",
        "solana": "TPS, epoch info, priority fees, supply data",
        "defillama": "Protocol TVL, 7d/30d changes, category breakdowns",
        "coingecko": "Token prices, market caps, volume, 7d/30d momentum",
    }
    for src, count in sorted(sources.items(), key=lambda x: x[1], reverse=True):
        lines.append(f"| {src.title()} | {count} | {source_descriptions.get(src, 'Various')} |")
    lines.append("")

    # Signal detection methodology
    lines.append("## Methodology: How Signals Are Detected and Ranked")
    lines.append("")
    lines.append("1. **Data Collection**: We query four public APIs (GitHub Search, Solana JSON-RPC, DeFi Llama, CoinGecko) with no authentication required.")
    lines.append("2. **Signal Extraction**: Each data point is converted to a Signal with a normalized strength score (0-1) based on:")
    lines.append("   - GitHub: log-scaled star count + recency bonus (pushed in last 7/30 days)")
    lines.append("   - Solana RPC: TPS relative to network capacity, fee pressure")
    lines.append("   - DeFi Llama: TVL magnitude + 7-day change percentage")
    lines.append("   - CoinGecko: Price momentum (7d change) + market cap weighting")
    lines.append("3. **Narrative Clustering**: Signals are grouped into narrative categories via keyword matching and category tags.")
    lines.append("4. **Ranking**: Each narrative is scored by: `avg_signal_strength + source_diversity_bonus + signal_count_bonus`")
    lines.append("   - Source diversity: +0.1 per unique data source (max 0.4)")
    lines.append("   - Count bonus: +0.03 per signal (max 0.3)")
    lines.append("")

    # Narrative ranking overview
    lines.append("## Narrative Rankings")
    lines.append("")
    lines.append("| Rank | Narrative | Score | Signals | Sources |")
    lines.append("|------|-----------|-------|---------|---------|")
    for i, n in enumerate(narratives, 1):
        sources_list = ", ".join(sorted(set(s.source for s in n.signals)))
        score_bar = _score_bar(n.score)
        lines.append(f"| {i} | {n.title} | {score_bar} {n.score:.2f} | {len(n.signals)} | {sources_list} |")
    lines.append("")

    # Detailed narrative sections
    lines.append("---")
    lines.append("")
    lines.append("## Detailed Narratives")
    lines.append("")

    for i, n in enumerate(narratives, 1):
        lines.append(f"### {i}. {n.title}")
        lines.append(f"**Score:** {n.score:.2f}/1.00 | **Category:** `{n.slug}` | **Signals:** {len(n.signals)}")
        lines.append("")
        lines.append(f"> {n.explanation}")
        lines.append("")

        # Key signals
        lines.append("**Key Signals:**")
        for s in sorted(n.signals, key=lambda x: x.strength, reverse=True)[:6]:
            lines.append(f"- [{s.source.upper()}] **{s.name}** (strength: {s.strength:.2f}) — {s.detail}")
        lines.append("")

        # Build ideas
        if n.ideas:
            lines.append(f"**Product Ideas ({len(n.ideas)}):**")
            for j, idea in enumerate(n.ideas, 1):
                lines.append(f"{j}. {idea}")
            lines.append("")

        lines.append("---")
        lines.append("")

    # Raw signal appendix
    lines.append("## Appendix: All Signals")
    lines.append("")
    lines.append("| Source | Category | Name | Strength | Detail |")
    lines.append("|--------|----------|------|----------|--------|")
    for s in sorted(all_signals, key=lambda x: x.strength, reverse=True):
        detail_short = s.detail[:100] + ("..." if len(s.detail) > 100 else "")
        lines.append(f"| {s.source} | {s.category} | {s.name} | {s.strength:.2f} | {detail_short} |")
    lines.append("")

    lines.append("---")
    lines.append(f"*Report generated by Solana Narrative Detection Tool v1.0 on {timestamp}*")

    return "\n".join(lines)

def generate_html_dashboard(narratives: list[Narrative], all_signals: list[Signal]) -> str:
    """Generate a simple HTML dashboard."""
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    narratives_html = ""
    for i, n in enumerate(narratives, 1):
        signals_html = "".join(
            f'<li><span class="src">[{s.source.upper()}]</span> <strong>{s.name}</strong> '
            f'<span class="strength">({s.strength:.2f})</span> — {s.detail}</li>'
            for s in sorted(n.signals, key=lambda x: x.strength, reverse=True)[:5]
        )
        ideas_html = "".join(f"<li>{idea}</li>" for idea in n.ideas)
        pct = int(n.score * 100)
        narratives_html += f"""
        <div class="narrative">
            <h3>{i}. {n.title} <span class="score">{n.score:.2f}</span></h3>
            <div class="bar-container"><div class="bar" style="width:{pct}%"></div></div>
            <p class="explanation">{n.explanation}</p>
            <h4>Key Signals</h4>
            <ul>{signals_html}</ul>
            <h4>Product Ideas</h4>
            <ol>{ideas_html}</ol>
        </div>
        """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Solana Narrative Dashboard</title>
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
         background: #0a0a0f; color: #e0e0e0; padding: 2rem; max-width: 1100px; margin: auto; }}
  h1 {{ color: #14f195; margin-bottom: 0.5rem; }}
  h2 {{ color: #9945ff; margin: 2rem 0 1rem; }}
  h3 {{ color: #e0e0e0; margin-bottom: 0.5rem; }}
  h4 {{ color: #888; margin: 1rem 0 0.5rem; font-size: 0.9rem; text-transform: uppercase; }}
  .meta {{ color: #666; margin-bottom: 2rem; }}
  .narrative {{ background: #12121a; border: 1px solid #222; border-radius: 12px;
                padding: 1.5rem; margin-bottom: 1.5rem; }}
  .score {{ color: #14f195; font-size: 0.85em; }}
  .bar-container {{ background: #1a1a2e; border-radius: 4px; height: 8px; margin: 0.5rem 0 1rem; }}
  .bar {{ background: linear-gradient(90deg, #9945ff, #14f195); height: 100%; border-radius: 4px; }}
  .explanation {{ color: #aaa; font-style: italic; margin-bottom: 1rem; }}
  ul, ol {{ padding-left: 1.5rem; }}
  li {{ margin-bottom: 0.4rem; line-height: 1.5; }}
  .src {{ color: #9945ff; font-size: 0.8em; }}
  .strength {{ color: #14f195; font-size: 0.8em; }}
  a {{ color: #14f195; }}
</style>
</head>
<body>
<h1>Solana Narrative Detection Dashboard</h1>
<p class="meta">Generated: {now} | Signals: {len(all_signals)} | Narratives: {len(narratives)}</p>

<h2>Detected Narratives (ranked by score)</h2>
{narratives_html}

<p class="meta" style="margin-top:3rem; text-align:center;">
  Generated by Solana Narrative Detection Tool v1.0
</p>
</body>
</html>"""

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _days_ago(n: int) -> str:
    return (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=n)).strftime("%Y-%m-%d")

def _is_recent(date_str: str, days: int) -> bool:
    try:
        dt = datetime.datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        return (datetime.datetime.now(datetime.timezone.utc) - dt).days <= days
    except Exception:
        return False

def _categorize_repo(query: str, topics: list, description: str) -> str:
    text = (query + " " + " ".join(topics) + " " + description).lower()
    mapping = [
        (["depin", "iot", "sensor", "wireless", "helium", "hivemapper"], "depin"),
        (["ai", "agent", "llm", "inference", "gpt", "machine learn"], "ai"),
        (["game", "gaming", "play-to", "metaverse"], "gaming"),
        (["nft", "collectible", "metaplex", "tensor", "compressed nft"], "nft"),
        (["pay", "commerce", "merchant", "visa", "shopify"], "payments"),
        (["mobile", "saga", "blink", "action"], "mobile"),
        (["defi", "swap", "amm", "lend", "yield", "dex", "liquidity"], "defi"),
        (["meme", "pump", "bonk"], "meme"),
        (["stable", "usdc", "rwa", "real world"], "stablecoin"),
    ]
    for keywords, cat in mapping:
        if any(kw in text for kw in keywords):
            return cat
    return "infra"

def _map_defi_category(cat: str) -> str:
    cat = cat.lower()
    mapping = {
        "dexes": "defi", "lending": "defi", "yield": "defi", "derivatives": "defi",
        "liquid staking": "defi", "bridge": "infra", "cdp": "defi",
        "yield aggregator": "defi", "farm": "defi", "indexes": "defi",
        "nft marketplace": "nft", "nft lending": "nft",
        "gaming": "gaming", "launchpad": "infra", "payments": "payments",
        "stablecoins": "stablecoin", "rwa": "stablecoin",
        "prediction market": "defi", "options": "defi",
    }
    return mapping.get(cat, "defi")

def _categorize_token(name: str, symbol: str) -> str:
    text = (name + " " + symbol).lower()
    if any(k in text for k in ["bonk", "wen", "meme", "pepe", "doge", "samo", "popcat"]):
        return "meme"
    if any(k in text for k in ["render", "helium", "hivemapper", "io.net"]):
        return "depin"
    if any(k in text for k in ["usdc", "usdt", "dai", "stable"]):
        return "stablecoin"
    if any(k in text for k in ["raydium", "orca", "jupiter", "drift", "marinade", "jito"]):
        return "defi"
    return "sol"

def _score_bar(score: float) -> str:
    filled = int(score * 10)
    return "[" + "#" * filled + "-" * (10 - filled) + "]"

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    print("=" * 60)
    print("  Solana Narrative Detection and Idea Generation Tool")
    print("=" * 60)
    print()

    # Collect signals from all sources
    all_signals: list[Signal] = []

    github_signals = fetch_github_signals()
    all_signals.extend(github_signals)

    solana_signals = fetch_solana_signals()
    all_signals.extend(solana_signals)

    defillama_signals = fetch_defillama_signals()
    all_signals.extend(defillama_signals)

    coingecko_signals = fetch_coingecko_signals()
    all_signals.extend(coingecko_signals)

    print(f"\n[Total] Collected {len(all_signals)} signals from {len(set(s.source for s in all_signals))} sources")

    # Detect narratives
    narratives = detect_narratives(all_signals)

    # Generate reports
    print("\n[Report] Generating markdown report...")
    md_report = generate_report(narratives, all_signals)
    report_path = OUTPUT_DIR / "report.md"
    report_path.write_text(md_report, encoding="utf-8")
    print(f"  Written to {report_path}")

    print("[Report] Generating HTML dashboard...")
    html_report = generate_html_dashboard(narratives, all_signals)
    html_path = OUTPUT_DIR / "dashboard.html"
    html_path.write_text(html_report, encoding="utf-8")
    print(f"  Written to {html_path}")

    # Summary
    print("\n" + "=" * 60)
    print("  NARRATIVE SUMMARY")
    print("=" * 60)
    for i, n in enumerate(narratives, 1):
        print(f"  {i}. [{n.score:.2f}] {n.title} ({len(n.signals)} signals)")
    print()
    print(f"Reports saved to: {OUTPUT_DIR}")
    print("Done!")

if __name__ == "__main__":
    main()
