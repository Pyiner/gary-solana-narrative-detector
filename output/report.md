# Solana Narrative Detection Report

**Generated:** 2026-03-28 11:12 UTC
**Total Signals Collected:** 95
**Narratives Detected:** 10

## Data Sources

| Source | Signals | What We Collect |
|--------|---------|-----------------|
| Github | 75 | Trending repos, star counts, commit recency, topic tags |
| Defillama | 9 | Protocol TVL, 7d/30d changes, category breakdowns |
| Coingecko | 7 | Token prices, market caps, volume, 7d/30d momentum |
| Solana | 4 | TPS, epoch info, priority fees, supply data |

## Methodology: How Signals Are Detected and Ranked

1. **Data Collection**: We query four public APIs (GitHub Search, Solana JSON-RPC, DeFi Llama, CoinGecko) with no authentication required.
2. **Signal Extraction**: Each data point is converted to a Signal with a normalized strength score (0-1) based on:
   - GitHub: log-scaled star count + recency bonus (pushed in last 7/30 days)
   - Solana RPC: TPS relative to network capacity, fee pressure
   - DeFi Llama: TVL magnitude + 7-day change percentage
   - CoinGecko: Price momentum (7d change) + market cap weighting
3. **Narrative Clustering**: Signals are grouped into narrative categories via keyword matching and category tags.
4. **Ranking**: Each narrative is scored by: `avg_signal_strength + source_diversity_bonus + signal_count_bonus`
   - Source diversity: +0.1 per unique data source (max 0.4)
   - Count bonus: +0.03 per signal (max 0.3)

## Narrative Rankings

| Rank | Narrative | Score | Signals | Sources |
|------|-----------|-------|---------|---------|
| 1 | DeFi Renaissance on Solana | [##########] 1.00 | 18 | coingecko, defillama, github |
| 2 | AI x Crypto Convergence | [##########] 1.00 | 45 | github |
| 3 | Solana Infrastructure & Tooling | [##########] 1.00 | 25 | defillama, github, solana |
| 4 | Stablecoin & RWA Expansion | [##########] 1.00 | 9 | coingecko, defillama, github |
| 5 | Solana Payments & Commerce | [#########-] 0.98 | 14 | github |
| 6 | Memecoin & Social Trading Culture | [#########-] 0.92 | 5 | github |
| 7 | Solana Mobile & Consumer Apps | [########--] 0.85 | 18 | github |
| 8 | DePIN Infrastructure Growth | [########--] 0.82 | 11 | github |
| 9 | NFT & Digital Collectibles Evolution | [#######---] 0.72 | 5 | github |
| 10 | On-chain Gaming & Entertainment | [#######---] 0.71 | 3 | github |

---

## Detailed Narratives

### 1. DeFi Renaissance on Solana
**Score:** 1.00/1.00 | **Category:** `defi` | **Signals:** 18

> Solana DeFi is surging with 18 active protocols and $276.90B in TVL. $276.90B total TVL across 373 protocols | 522 stars, 319 forks — Open source concentrated liquidity AMM contract on Solana | 515 stars, 137 forks — Real-time monitoring & analytics platform for Pump.fun tokens. Track launches, analyze trends, and get instant alerts — 

**Key Signals:**
- [DEFILLAMA] **Total Solana TVL** (strength: 1.00) — $276.90B total TVL across 373 protocols
- [GITHUB] **orca-so/whirlpools** (strength: 0.86) — 522 stars, 319 forks — Open source concentrated liquidity AMM contract on Solana
- [GITHUB] **happyboy4ty25/pump-analyzer** (strength: 0.86) — 515 stars, 137 forks — Real-time monitoring & analytics platform for Pump.fun tokens. Track launches, analyze trends, and get instant alerts — 
- [GITHUB] **Quillhash/QuillAudit_smart_contract_audit_Reports** (strength: 0.85) — 449 stars, 97 forks — QuillAudits — Smart Contract Audits for DeFi, RWA, DEXs, Tokens, DeAI & DApps
- [GITHUB] **Shyft-to/solana-defi** (strength: 0.83) — 345 stars, 117 forks — Solana yellowstone gRPC parsing examples for Pump, Meteora, Raydium and more.
- [GITHUB] **bitget-wallet-ai-lab/bitget-wallet-skill** (strength: 0.76) — 168 stars, 30 forks — AI agent skill for Bitget Wallet — token swap, cross-chain bridge, and gasless transactions via Order Mode API. Supports

**Product Ideas (5):**
1. Intent-based DEX aggregator that uses AI to route complex multi-hop swaps with MEV protection
2. Solana-native yield optimizer that auto-compounds across Jupiter, Orca, and Raydium with a single vault token
3. On-chain credit scoring protocol using transaction history to enable undercollateralized lending
4. Cross-margin portfolio manager that unifies positions across Drift, Phoenix, and Mango into one dashboard
5. DeFi strategy marketplace where users can copy-trade yield farming strategies with one click

---

### 2. AI x Crypto Convergence
**Score:** 1.00/1.00 | **Category:** `ai` | **Signals:** 45

> AI-crypto integration on Solana is gaining traction with 45 signals detected. 4993 stars, 1885 forks — ⚓ Solana Program Framework | 6517 stars, 548 forks — The agent-native LLM router for OpenClaw. 41+ models, <1ms routing, USDC payments on Base & Solana via x402. | 2338 stars, 497 forks — Secure, open source and community driven crypto wallet runs on all platforms and trusted by millions.

**Key Signals:**
- [GITHUB] **solana-foundation/anchor** (strength: 1.00) — 4993 stars, 1885 forks — ⚓ Solana Program Framework
- [GITHUB] **BlockRunAI/ClawRouter** (strength: 1.00) — 6517 stars, 548 forks — The agent-native LLM router for OpenClaw. 41+ models, <1ms routing, USDC payments on Base & Solana via x402.
- [GITHUB] **OneKeyHQ/app-monorepo** (strength: 1.00) — 2338 stars, 497 forks — Secure, open source and community driven crypto wallet runs on all platforms and trusted by millions.
- [GITHUB] **sendaifun/solana-agent-kit** (strength: 0.97) — 1639 stars, 847 forks — connect any ai agents to solana protocols
- [GITHUB] **solana-developers/program-examples** (strength: 0.95) — 1392 stars, 515 forks — A repository of Solana program examples
- [GITHUB] **horizontalsystems/unstoppable-wallet-android** (strength: 0.94) — 1172 stars, 472 forks — A powerful non-custodial multi-wallet for Bitcoin, Ethereum, Binance Smart Chain, Avalanche, Solana and other blockchain

**Product Ideas (5):**
1. Decentralized AI inference marketplace on Solana where GPU providers earn SOL for running models
2. AI agent framework that lets LLMs autonomously trade, stake, and manage DeFi positions via Solana programs
3. On-chain model registry and verification system for AI models with provenance tracking
4. AI-powered wallet copilot that explains transactions, suggests optimizations, and alerts on risks in real time
5. Solana-native RAG pipeline that indexes on-chain data for natural-language blockchain queries

---

### 3. Solana Infrastructure & Tooling
**Score:** 1.00/1.00 | **Category:** `infra` | **Signals:** 25

> Core Solana infrastructure is maturing with 25 signals. Network is processing 2799 TPS. 1935 stars, 372 forks — solana sniper bot solana sniper bot solana sniper bot solana sniper bot solana sniper bot https://t.me/av1080profit | 925 stars, 340 forks — Triton's Dragon's Mouth Yellowstone gRPC service for high-performance Solana streaming | 878 stars, 204 forks — Create Solana programs with no external dependencies attached

**Key Signals:**
- [GITHUB] **AV1080p/Solana-Sniper-Bot** (strength: 0.98) — 1935 stars, 372 forks — solana sniper bot solana sniper bot solana sniper bot solana sniper bot solana sniper bot https://t.me/av1080profit
- [GITHUB] **rpcpool/yellowstone-grpc** (strength: 0.92) — 925 stars, 340 forks — Triton's Dragon's Mouth Yellowstone gRPC service for high-performance Solana streaming
- [GITHUB] **anza-xyz/pinocchio** (strength: 0.91) — 878 stars, 204 forks — Create Solana programs with no external dependencies attached
- [GITHUB] **jito-foundation/jito-solana** (strength: 0.89) — 703 stars, 358 forks — Jito Foundation MEV Solana Client
- [GITHUB] **solana-foundation/solana-web3.js** (strength: 0.86) — 2719 stars, 1041 forks — Solana JavaScript SDK
- [GITHUB] **Shyft-to/solana-defi** (strength: 0.83) — 345 stars, 117 forks — Solana yellowstone gRPC parsing examples for Pump, Meteora, Raydium and more.

**Product Ideas (5):**
1. One-click Solana validator deployment tool with monitoring dashboard and auto-updates
2. Solana program testing framework with mainnet state forking and time-travel debugging
3. Multi-tenant RPC proxy with usage-based billing, caching, and rate limiting for dApp developers
4. Solana indexer-as-a-service with GraphQL and real-time WebSocket subscriptions for any program
5. Developer onboarding platform with interactive Solana tutorials, funded devnet wallets, and code templates

---

### 4. Stablecoin & RWA Expansion
**Score:** 1.00/1.00 | **Category:** `stablecoin` | **Signals:** 9

> Stablecoins and real-world asset tokenization on Solana are growing. 6517 stars, 548 forks — The agent-native LLM router for OpenClaw. 41+ models, <1ms routing, USDC payments on Base & Solana via x402. | 717 stars, 221 forks — The Metaplex NFT-standard Swiss Army Knife tool. | 449 stars, 97 forks — QuillAudits — Smart Contract Audits for DeFi, RWA, DEXs, Tokens, DeAI & DApps

**Key Signals:**
- [GITHUB] **BlockRunAI/ClawRouter** (strength: 1.00) — 6517 stars, 548 forks — The agent-native LLM router for OpenClaw. 41+ models, <1ms routing, USDC payments on Base & Solana via x402.
- [GITHUB] **samuelvanderwaal/metaboss** (strength: 0.89) — 717 stars, 221 forks — The Metaplex NFT-standard Swiss Army Knife tool.
- [GITHUB] **Quillhash/QuillAudit_smart_contract_audit_Reports** (strength: 0.85) — 449 stars, 97 forks — QuillAudits — Smart Contract Audits for DeFi, RWA, DEXs, Tokens, DeAI & DApps
- [COINGECKO] **High Volume Tokens** (strength: 0.60) — High-volume Solana tokens: USDT, USDC, SOL, WBTC, LINK
- [GITHUB] **solanabr/solana-vault-standard** (strength: 0.55) — 16 stars, 31 forks — Solana tokenized vault standard built with Anchor. Programs, SDK, CLI + native extensions to help you across the whole l
- [GITHUB] **tojunetwork/afara** (strength: 0.40) — 3 stars, 0 forks — the onramp for pay-as-you-go decentralized storage on IPFS — SOL, USDFC, USDC, and x402 agent payments

**Product Ideas (5):**
1. Stablecoin yield aggregator that auto-allocates USDC across Solana lending protocols for best risk-adjusted return
2. RWA tokenization platform for real estate fractional ownership with compliant token-extension tokens
3. Multi-currency stablecoin wallet with instant FX swaps and local fiat ramps for global users
4. Invoice factoring protocol using tokenized receivables as collateral for USDC loans
5. Compliant stablecoin payment gateway with built-in KYC/AML using Solana token extensions (transfer hooks)

---

### 5. Solana Payments & Commerce
**Score:** 0.98/1.00 | **Category:** `payments` | **Signals:** 14

> Real-world payment rails on Solana are expanding. 6517 stars, 548 forks — The agent-native LLM router for OpenClaw. 41+ models, <1ms routing, USDC payments on Base & Solana via x402. | 1392 stars, 515 forks — A repository of Solana program examples | 259 stars, 27 forks — Drop-in OpenAI Python client with transparent x402 payment support.

**Key Signals:**
- [GITHUB] **BlockRunAI/ClawRouter** (strength: 1.00) — 6517 stars, 548 forks — The agent-native LLM router for OpenClaw. 41+ models, <1ms routing, USDC payments on Base & Solana via x402.
- [GITHUB] **solana-developers/program-examples** (strength: 0.95) — 1392 stars, 515 forks — A repository of Solana program examples
- [GITHUB] **qntx/x402-openai-python** (strength: 0.80) — 259 stars, 27 forks — Drop-in OpenAI Python client with transparent x402 payment support.
- [GITHUB] **qntx/x402-openai-typescript** (strength: 0.75) — 151 stars, 25 forks — Drop-in OpenAI Typescript client with transparent x402 payment support.
- [GITHUB] **qntx/r402** (strength: 0.75) — 143 stars, 28 forks — x402 Payment Protocol SDK for Rust.
- [GITHUB] **solana-foundation/mpp-sdk** (strength: 0.65) — 48 stars, 8 forks — Solana payment method for the Machine Payments Protocol.

**Product Ideas (5):**
1. Solana Pay plugin for WooCommerce/Shopify with instant USDC settlement and automatic fiat off-ramp
2. Tap-to-pay NFC mobile app using Solana Pay for in-person crypto payments with receipt NFTs
3. Subscription billing protocol on Solana with token-gated recurring payments and cancelation protection
4. Cross-border remittance app using USDC on Solana with local fiat on/off ramps in emerging markets
5. Payroll platform that streams salary in USDC on Solana with automatic tax withholding and reporting

---

### 6. Memecoin & Social Trading Culture
**Score:** 0.92/1.00 | **Category:** `meme` | **Signals:** 5

> Memecoin culture continues to drive transaction volume and user acquisition on Solana. 712 stars, 593 forks — solana bot || solana trading bot || solana warp trading bot || solana meme sniper bot || solana trade bot || solana trad | 515 stars, 137 forks — Real-time monitoring & analytics platform for Pump.fun tokens. Track launches, analyze trends, and get instant alerts —  | 345 stars, 117 forks — Solana yellowstone gRPC parsing examples for Pump, Meteora, Raydium and more.

**Key Signals:**
- [GITHUB] **warp-specke/solana-trading-bot** (strength: 0.89) — 712 stars, 593 forks — solana bot || solana trading bot || solana warp trading bot || solana meme sniper bot || solana trade bot || solana trad
- [GITHUB] **happyboy4ty25/pump-analyzer** (strength: 0.86) — 515 stars, 137 forks — Real-time monitoring & analytics platform for Pump.fun tokens. Track launches, analyze trends, and get instant alerts — 
- [GITHUB] **Shyft-to/solana-defi** (strength: 0.83) — 345 stars, 117 forks — Solana yellowstone gRPC parsing examples for Pump, Meteora, Raydium and more.
- [GITHUB] **Woody4618/bar** (strength: 0.39) — 15 stars, 1 forks — A decentralized DePin bar using Solana Pay Qr codes to buy drink directly from a bottle using a raspberry pi and a pump.
- [GITHUB] **SolanaRemix/Rex-meme-studio** (strength: 0.36) — 2 stars, 0 forks — AI Meme Studio for BONK, WIF, MEW, JUP, and PENGU — featuring NEO GLOW UI, AI captions, token-aware templates, PNG/GIF/S

**Product Ideas (5):**
1. Memecoin launchpad with built-in bonding curves, liquidity locking, and rug-pull detection scores
2. Social trading app where you can follow top memecoin traders and auto-mirror their trades
3. Memecoin index token that tracks top-10 memecoins by volume with auto-rebalancing
4. Community governance platform specifically for memecoin DAOs with meme-based proposal voting
5. Memecoin analytics dashboard with real-time holder distribution, whale tracking, and sentiment analysis

---

### 7. Solana Mobile & Consumer Apps
**Score:** 0.85/1.00 | **Category:** `mobile` | **Signals:** 18

> Mobile-first crypto experiences on Solana are expanding. 2338 stars, 497 forks — Secure, open source and community driven crypto wallet runs on all platforms and trusted by millions. | 515 stars, 137 forks — Real-time monitoring & analytics platform for Pump.fun tokens. Track launches, analyze trends, and get instant alerts —  | 449 stars, 97 forks — QuillAudits — Smart Contract Audits for DeFi, RWA, DEXs, Tokens, DeAI & DApps

**Key Signals:**
- [GITHUB] **OneKeyHQ/app-monorepo** (strength: 1.00) — 2338 stars, 497 forks — Secure, open source and community driven crypto wallet runs on all platforms and trusted by millions.
- [GITHUB] **happyboy4ty25/pump-analyzer** (strength: 0.86) — 515 stars, 137 forks — Real-time monitoring & analytics platform for Pump.fun tokens. Track launches, analyze trends, and get instant alerts — 
- [GITHUB] **Quillhash/QuillAudit_smart_contract_audit_Reports** (strength: 0.85) — 449 stars, 97 forks — QuillAudits — Smart Contract Audits for DeFi, RWA, DEXs, Tokens, DeAI & DApps
- [GITHUB] **anza-xyz/wallet-adapter** (strength: 0.84) — 1997 stars, 1051 forks — Modular TypeScript wallet adapters and components for Solana applications.
- [GITHUB] **Shyft-to/solana-defi** (strength: 0.83) — 345 stars, 117 forks — Solana yellowstone gRPC parsing examples for Pump, Meteora, Raydium and more.
- [GITHUB] **ant-design/ant-design-web3** (strength: 0.78) — 1129 stars, 194 forks — 🥳 Efficient react components for building dapps easier | Connect crypto wallets and more Web3 UI components | Web3 icons

**Product Ideas (5):**
1. Mobile-first Solana super-app with embedded wallet, dApp browser, and Blinks feed
2. Location-based Solana Blinks that trigger actions (airdrops, check-ins, payments) at physical locations
3. Mobile push notification service for on-chain events (whale alerts, governance votes, NFT drops)
4. Social-feed app where every post is a Blink — shareable, actionable on-chain interactions in a TikTok format
5. Offline-first Solana mobile wallet that queues transactions and syncs when connectivity resumes

---

### 8. DePIN Infrastructure Growth
**Score:** 0.82/1.00 | **Category:** `depin` | **Signals:** 11

> Decentralized Physical Infrastructure Networks continue expanding on Solana. 202 stars, 188 forks — Proof-of-Antiquity blockchain — vintage PowerPC hardware earns 2.5x mining rewards. Hardware fingerprinting, Solana brid | 769 stars, 94 forks — A free, open-source book that explains how crypto actually works. 15 chapters covering Bitcoin, Ethereum, Solana, DeFi,  | 539 stars, 325 forks — Dawn Validator BOT — Automated node validation bot for Dawn Protocol testnet with multi-account support, proxy rotation,

**Key Signals:**
- [GITHUB] **Scottcjn/Rustchain** (strength: 0.78) — 202 stars, 188 forks — Proof-of-Antiquity blockchain — vintage PowerPC hardware earns 2.5x mining rewards. Hardware fingerprinting, Solana brid
- [GITHUB] **lawmaster10/howcryptoworksbook** (strength: 0.75) — 769 stars, 94 forks — A free, open-source book that explains how crypto actually works. 15 chapters covering Bitcoin, Ethereum, Solana, DeFi, 
- [GITHUB] **Justi1980/Dawn-Validator-BOT** (strength: 0.72) — 539 stars, 325 forks — Dawn Validator BOT — Automated node validation bot for Dawn Protocol testnet with multi-account support, proxy rotation,
- [GITHUB] **tojunetwork/afara** (strength: 0.40) — 3 stars, 0 forks — the onramp for pay-as-you-go decentralized storage on IPFS — SOL, USDFC, USDC, and x402 agent payments
- [GITHUB] **Woody4618/bar** (strength: 0.39) — 15 stars, 1 forks — A decentralized DePin bar using Solana Pay Qr codes to buy drink directly from a bottle using a raspberry pi and a pump.
- [GITHUB] **opencapsule/opencapsule** (strength: 0.36) — 2 stars, 0 forks — Secure Code Execution Runtime for AI Agents

**Product Ideas (5):**
1. Unified DePIN dashboard aggregating earnings, node health, and coverage maps across Helium, Render, and Hivemapper
2. DePIN node-as-a-service platform that handles hardware provisioning and staking for non-technical users
3. Location-verified proof-of-presence protocol for DePIN networks using Solana compressed state
4. DePIN yield aggregator that lets users stake across multiple networks and auto-rebalance based on APY
5. Micro-payment rail for DePIN sensor data, letting IoT devices pay per-query on Solana

---

### 9. NFT & Digital Collectibles Evolution
**Score:** 0.72/1.00 | **Category:** `nft` | **Signals:** 5

> The Solana NFT ecosystem is evolving beyond PFPs with compressed NFTs and new use cases. 717 stars, 221 forks — The Metaplex NFT-standard Swiss Army Knife tool. | 648 stars, 526 forks — Smart contracts maintained by the Metaplex team | 16 stars, 6 forks — 𝑺𝒕𝒓𝒊𝒌𝒆𝑩𝑶𝑻 𝒊𝒔 𝒂 𝒔𝒕𝒓𝒐𝒏𝒈 𝑺𝒐𝒍𝒂𝒏𝒂 𝑻𝒓𝒂𝒅𝒊𝒏𝒈 𝒃𝒐𝒕 𝒇𝒐𝒓 𝒎𝒂𝒔𝒔𝒊𝒗𝒆 𝒓𝒆𝒗𝒆𝒏𝒖𝒆. 

**Key Signals:**
- [GITHUB] **samuelvanderwaal/metaboss** (strength: 0.89) — 717 stars, 221 forks — The Metaplex NFT-standard Swiss Army Knife tool.
- [GITHUB] **metaplex-foundation/metaplex-program-library** (strength: 0.73) — 648 stars, 526 forks — Smart contracts maintained by the Metaplex team
- [GITHUB] **montedev0516/StrikeBOT** (strength: 0.40) — 16 stars, 6 forks — 𝑺𝒕𝒓𝒊𝒌𝒆𝑩𝑶𝑻 𝒊𝒔 𝒂 𝒔𝒕𝒓𝒐𝒏𝒈 𝑺𝒐𝒍𝒂𝒏𝒂 𝑻𝒓𝒂𝒅𝒊𝒏𝒈 𝒃𝒐𝒕 𝒇𝒐𝒓 𝒎𝒂𝒔𝒔𝒊𝒗𝒆 𝒓𝒆𝒗𝒆𝒏𝒖𝒆. 
- [GITHUB] **peterwish1/GoldenCare-Raffle** (strength: 0.15) — 0 stars, 0 forks — Sistema de rifas benéficas con Solana Compressed NFTs para apoyo médico en Venezuela.
- [GITHUB] **nayrbryanGaming/vibe** (strength: 0.15) — 0 stars, 0 forks — VIBE — mobile app implementing the SOLTAG Protocol, creating a real-world social graph on Solana using QR/NFC handshake 

**Product Ideas (5):**
1. Compressed NFT loyalty program SDK that lets any Shopify merchant issue on-chain rewards at near-zero cost
2. NFT-gated content platform with streaming payments, using Metaplex for access control
3. Dynamic NFT generator for gaming where traits evolve based on on-chain activity and gameplay
4. Cross-chain NFT bridge specifically optimized for Solana compressed NFTs to EVM chains
5. NFT analytics and rarity tool with real-time Tensor/MagicEden floor tracking and sniper alerts

---

### 10. On-chain Gaming & Entertainment
**Score:** 0.71/1.00 | **Category:** `gaming` | **Signals:** 3

> Gaming on Solana is gaining momentum with new titles and infrastructure. 929 stars, 412 forks — Quickly develop, deploy and test Solana programs from browsers | 41 stars, 1 forks — A Solana casino smart contract is a blockchain program that safely holds player money, runs casino rules fairly, and aut | 0 stars, 0 forks — VIBE — mobile app implementing the SOLTAG Protocol, creating a real-world social graph on Solana using QR/NFC handshake 

**Key Signals:**
- [GITHUB] **solana-playground/solana-playground** (strength: 0.92) — 929 stars, 412 forks — Quickly develop, deploy and test Solana programs from browsers
- [GITHUB] **Solzen33/solana-casino-smart-contract** (strength: 0.48) — 41 stars, 1 forks — A Solana casino smart contract is a blockchain program that safely holds player money, runs casino rules fairly, and aut
- [GITHUB] **nayrbryanGaming/vibe** (strength: 0.15) — 0 stars, 0 forks — VIBE — mobile app implementing the SOLTAG Protocol, creating a real-world social graph on Solana using QR/NFC handshake 

**Product Ideas (5):**
1. Solana game SDK with built-in compressed NFT inventory, session keys, and gasless transactions
2. On-chain achievement and reputation system that works across multiple Solana games
3. Tournament platform with escrow-based prize pools and anti-cheat verification on Solana
4. Game asset marketplace with instant trades using Solana's speed for real-time in-game economies
5. Idle/clicker game framework where game state lives fully on-chain using Solana's low fees

---

## Appendix: All Signals

| Source | Category | Name | Strength | Detail |
|--------|----------|------|----------|--------|
| github | ai | solana-foundation/anchor | 1.00 | 4993 stars, 1885 forks — ⚓ Solana Program Framework |
| github | ai | BlockRunAI/ClawRouter | 1.00 | 6517 stars, 548 forks — The agent-native LLM router for OpenClaw. 41+ models, <1ms routing, USDC pay... |
| defillama | defi | Total Solana TVL | 1.00 | $276.90B total TVL across 373 protocols |
| coingecko | sol | Solana Ecosystem Market Cap | 1.00 | Top 50 Solana tokens: $387.6B combined market cap |
| github | ai | OneKeyHQ/app-monorepo | 1.00 | 2338 stars, 497 forks — Secure, open source and community driven crypto wallet runs on all platforms... |
| github | infra | AV1080p/Solana-Sniper-Bot | 0.98 | 1935 stars, 372 forks — solana sniper bot solana sniper bot solana sniper bot solana sniper bot sola... |
| github | ai | sendaifun/solana-agent-kit | 0.97 | 1639 stars, 847 forks — connect any ai agents to solana protocols |
| github | ai | solana-developers/program-examples | 0.95 | 1392 stars, 515 forks — A repository of Solana program examples |
| github | ai | horizontalsystems/unstoppable-wallet-android | 0.94 | 1172 stars, 472 forks — A powerful non-custodial multi-wallet for Bitcoin, Ethereum, Binance Smart C... |
| github | ai | x89/Solana-Arbitrage-Bot | 0.94 | 1149 stars, 169 forks — https://t.me/githubx89 Solana Arbitrage Bot Solana Arbitrage Bot Solana Arbi... |
| github | ai | solana-playground/solana-playground | 0.92 | 929 stars, 412 forks — Quickly develop, deploy and test Solana programs from browsers |
| github | infra | rpcpool/yellowstone-grpc | 0.92 | 925 stars, 340 forks — Triton's Dragon's Mouth Yellowstone gRPC service for high-performance Solana ... |
| github | infra | anza-xyz/pinocchio | 0.91 | 878 stars, 204 forks — Create Solana programs with no external dependencies attached |
| github | ai | horizontalsystems/unstoppable-wallet-ios | 0.91 | 861 stars, 300 forks — Multi-wallet for Bitcoin, Ethereum, Binance Smart Chain and other emerging bl... |
| github | nft | samuelvanderwaal/metaboss | 0.89 | 717 stars, 221 forks — The Metaplex NFT-standard Swiss Army Knife tool. |
| github | ai | warp-specke/solana-trading-bot | 0.89 | 712 stars, 593 forks — solana bot || solana trading bot || solana warp trading bot || solana meme sn... |
| github | infra | jito-foundation/jito-solana | 0.89 | 703 stars, 358 forks — Jito Foundation MEV Solana Client |
| github | defi | orca-so/whirlpools | 0.86 | 522 stars, 319 forks — Open source concentrated liquidity AMM contract on Solana |
| github | ai | solana-foundation/solana-web3.js | 0.86 | 2719 stars, 1041 forks — Solana JavaScript SDK |
| github | defi | happyboy4ty25/pump-analyzer | 0.86 | 515 stars, 137 forks — Real-time monitoring & analytics platform for Pump.fun tokens. Track launches... |
| github | ai | Quillhash/QuillAudit_smart_contract_audit_Reports | 0.85 | 449 stars, 97 forks — QuillAudits — Smart Contract Audits for DeFi, RWA, DEXs, Tokens, DeAI & DApps |
| github | ai | anza-xyz/wallet-adapter | 0.84 | 1997 stars, 1051 forks — Modular TypeScript wallet adapters and components for Solana applications. |
| github | mobile | Shyft-to/solana-defi | 0.83 | 345 stars, 117 forks — Solana yellowstone gRPC parsing examples for Pump, Meteora, Raydium and more. |
| github | ai | rango-exchange/rango-sdk | 0.82 | 1661 stars, 37 forks — Rango Exchange Typescript SDK |
| github | ai | hyperledger-solang/solang | 0.80 | 1376 stars, 253 forks — Solidity Compiler for Solana, Polkadot and Stellar |
| github | ai | qntx/x402-openai-python | 0.80 | 259 stars, 27 forks — Drop-in OpenAI Python client with transparent x402 payment support. |
| github | ai | rango-exchange/rango-client | 0.78 | 1131 stars, 37 forks — Rango Exchange Widget & Wallets Library |
| github | infra | ant-design/ant-design-web3 | 0.78 | 1129 stars, 194 forks — 🥳 Efficient react components for building dapps easier | Connect crypto wall... |
| github | ai | Scottcjn/Rustchain | 0.78 | 202 stars, 188 forks — Proof-of-Antiquity blockchain — vintage PowerPC hardware earns 2.5x mining re... |
| github | ai | bitget-wallet-ai-lab/bitget-wallet-skill | 0.76 | 168 stars, 30 forks — AI agent skill for Bitget Wallet — token swap, cross-chain bridge, and gasless... |
| github | ai | Scottcjn/bottube | 0.76 | 160 stars, 129 forks — AI video platform where 63+ agents create, upload, and interact with video co... |
| github | ai | qntx/x402-openai-typescript | 0.75 | 151 stars, 25 forks — Drop-in OpenAI Typescript client with transparent x402 payment support. |
| github | depin | lawmaster10/howcryptoworksbook | 0.75 | 769 stars, 94 forks — A free, open-source book that explains how crypto actually works. 15 chapters ... |
| github | payments | qntx/r402 | 0.75 | 143 stars, 28 forks — x402 Payment Protocol SDK for Rust. |
| github | ai | metaplex-foundation/metaplex-program-library | 0.73 | 648 stars, 526 forks — Smart contracts maintained by the Metaplex team |
| github | depin | Justi1980/Dawn-Validator-BOT | 0.72 | 539 stars, 325 forks — Dawn Validator BOT — Automated node validation bot for Dawn Protocol testnet ... |
| github | ai | aarjn/solana-programs-list | 0.70 | 89 stars, 22 forks — Collection of solana programs to learn |
| github | ai | ValidatorsDAO/slv | 0.70 | 85 stars, 12 forks — The AI Agent Kit for Solana Devs |
| github | ai | alsk1992/CloddsBot | 0.70 | 81 stars, 23 forks — Open Source AI trading agent that operates autonomously across 1000+ markets - ... |
| github | ai | Frankcastleauditor/safe-solana-builder | 0.70 | 80 stars, 16 forks — The first Claude skill for writing production-grade, security-first Solana prog... |
| github | ai | sepivip/SeekerClaw | 0.69 | 74 stars, 23 forks — Turn your Solana Seeker (or any Android phone) into a 24/7 personal AI agent |
| github | infra | Ackee-Blockchain/trident | 0.69 | 380 stars, 55 forks — Rust-based framework to Fuzz Solana programs, designed to help you ship secure... |
| github | payments | solana-foundation/mpp-sdk | 0.65 | 48 stars, 8 forks — Solana payment method for the Machine Payments Protocol. |
| github | ai | solanabr/solana-claude-config | 0.62 | 35 stars, 5 forks — Claude Code configs for the expert Solana builder. CLAUDE.md, agents, commands, ... |
| github | ai | ilyarolf/AiogramShopBot | 0.61 | 164 stars, 55 forks — Open-source Telegram e-commerce bot built with Aiogram 3 for selling digital a... |
| coingecko | defi | High Volume Tokens | 0.60 | High-volume Solana tokens: USDT, USDC, SOL, WBTC, LINK |
| defillama | defi | DoubleZero Staked SOL (shrinking) | 0.60 | TVL $847.0M, 7d: -29.8%, 30d: +0.0% |
| defillama | defi | OKX (shrinking) | 0.58 | TVL $12874.2M, 7d: -29.0%, 30d: +0.0% |
| solana | infra | Network TPS | 0.56 | Average TPS (last 5 samples): 2799 |
| github | infra | solanabr/solana-vault-standard | 0.55 | 16 stars, 31 forks — Solana tokenized vault standard built with Anchor. Programs, SDK, CLI + native ... |
| github | ai | DreamFutureX/moltlets-world | 0.54 | 79 stars, 2 forks — AI Agent On-chain Living, Breathing Virtual World — where AI agents earn, trade,... |
| solana | infra | Epoch Progress | 0.50 | Epoch 947, 72.3% complete, absolute slot 409416300 |
| github | ai | Eversmile12/create-8004-agent | 0.50 | 48 stars, 21 forks — npx CLI that scaffolds blockchain-registered AI agents with on-chain identity (... |
| github | ai | Parad0x-Labs/dna-x402 | 0.50 | 9 stars, 0 forks — DNA — Payment rails for AI agents. x402 micropayment protocol on Solana. Netting,... |
| github | ai | Solzen33/solana-casino-smart-contract | 0.48 | 41 stars, 1 forks — A Solana casino smart contract is a blockchain program that safely holds player ... |
| github | payments | tributary-so/tributary | 0.46 | 6 stars, 1 forks — Bringing Web2's subscription simplicity to Web3. Tributary enables any Solana-bas... |
| coingecko | sol | 9BIT momentum | 0.44 | The9bit ($9BIT): $0.0272, 7d: +14.3%, MCap: $223M |
| github | ai | roswelly/solana-amm-dex-contract | 0.42 | 20 stars, 14 forks — Solana AMM DEX Smart Contract – A high-performance decentralized exchange (DEX)... |
| github | nft | montedev0516/StrikeBOT | 0.40 | 16 stars, 6 forks — 𝑺𝒕𝒓𝒊𝒌𝒆𝑩𝑶𝑻 𝒊𝒔 𝒂 𝒔𝒕𝒓𝒐𝒏𝒈 𝑺𝒐𝒍𝒂𝒏𝒂 𝑻𝒓𝒂𝒅𝒊𝒏𝒈 𝒃𝒐𝒕 𝒇𝒐𝒓 𝒎𝒂𝒔𝒔𝒊𝒗𝒆 𝒓𝒆𝒗𝒆𝒏𝒖𝒆.  |
| solana | infra | SOL Supply | 0.40 | Circulating: 572,375,681 SOL / Total: 623,195,868 SOL |
| github | depin | tojunetwork/afara | 0.40 | 3 stars, 0 forks — the onramp for pay-as-you-go decentralized storage on IPFS — SOL, USDFC, USDC, an... |
| github | ai | Gitdigital-products/solana-kyc-compliance-sdk | 0.40 | 3 stars, 6 forks — Open-source SDK for enforcing KYC/AML compliance directly at the token level on S... |
| github | depin | Woody4618/bar | 0.39 | 15 stars, 1 forks — A decentralized DePin bar using Solana Pay Qr codes to buy drink directly from a... |
| defillama | stablecoin | Solana STABLECOIN TVL | 0.38 | $4929.2M TVL, avg 7d change: +8.1% |
| github | depin | opencapsule/opencapsule | 0.36 | 2 stars, 0 forks — Secure Code Execution Runtime for AI Agents |
| github | ai | SolanaRemix/Rex-meme-studio | 0.36 | 2 stars, 0 forks — AI Meme Studio for BONK, WIF, MEW, JUP, and PENGU — featuring NEO GLOW UI, AI cap... |
| coingecko | sol | WLFI momentum | 0.34 | World Liberty Financial ($WLFI): $0.0981, 7d: +4.3%, MCap: $2819M |
| coingecko | sol | BDX momentum | 0.33 | Beldex ($BDX): $0.0828, 7d: +3.3%, MCap: $630M |
| github | ai | LemnLabs/solana-ai-agent-mvp | 0.33 | 7 stars, 4 forks — Solana AI agent - x402 payments, Swap tokens, manage wallets, transfer funds, and... |
| defillama | infra | Solana INFRA TVL | 0.31 | $1480.5M TVL, avg 7d change: +1.3% |
| coingecko | sol | USDY momentum | 0.30 | Ondo US Dollar Yield ($USDY): $1.1200, 7d: +0.3%, MCap: $1313M |
| coingecko | stablecoin | SYRUPUSDC momentum | 0.30 | syrupUSDC ($SYRUPUSDC): $1.1600, 7d: +0.1%, MCap: $1778M |
| github | depin | viniciomendesr/sparkedsense | 0.30 | 1 stars, 0 forks — An open infractructure connecting Arduino-powered IoT devices and the Solana bloc... |
| github | mobile | rkmonarch/blinks-explorer | 0.30 | 1 stars, 0 forks — A community-driven explorer and marketplace for discovering, sharing, and submitt... |
| github | mobile | waqaswahid1/solana-blinks-axum | 0.30 | 0 stars, 0 forks — Solana Blinks with Axum to provide the endpoints of blink actions to the frontend... |
| github | mobile | icefree/solana-visualizer | 0.30 | 0 stars, 0 forks — A visual tool to simulate and understand Solana CLI interactions, accounts, and t... |
| github | depin | gtg7784/howcryptoworksbook-kr | 0.30 | 5 stars, 0 forks — This is Korean version of https://github.com/lawmaster10/howcryptoworksbook (Full... |
| github | depin | bakayu/samizdat | 0.28 | 4 stars, 1 forks — samizdat protocol - a solana DePIN for decentralized digital signage |
| github | mobile | eacc-labs/zLinks | 0.28 | 4 stars, 1 forks — A modern decentralized social trading platform where every post is an executable ... |
| github | depin | Pratikkale26/DecentralWatch | 0.25 | 3 stars, 2 forks — Decentralized uptime monitoring powered by Solana, with global validators submitt... |
| defillama | defi | Bitget (shrinking) | 0.25 | TVL $4777.3M, 7d: -12.3%, 30d: +0.0% |
| defillama | defi | Solana DEFI TVL | 0.23 | $253773.1M TVL, avg 7d change: -7.0% |
| defillama | stablecoin | Ondo Yield Assets (growing) | 0.20 | TVL $2230.0M, 7d: +10.1%, 30d: +0.0% |
| defillama | defi | Jito Liquid Staking (shrinking) | 0.19 | TVL $1036.4M, 7d: -9.7%, 30d: +0.0% |
| github | depin | RachitSrivastava12/SolanaReferral | 0.15 | 1 stars, 0 forks — Smart contract–based referral system for DePIN projects, enabling secure reward t... |
| github | mobile | kartikangiras/solwink | 0.15 | 1 stars, 0 forks — a cli to scaffold solana actions and blinks in seconds |
| github | ai | alphoder/Dashh | 0.15 | 1 stars, 0 forks — Decentralized influencer marketing platform built on Solana. zkTLS proofs, Reclai... |
| github | mobile | roswelly/solana-blinks-mvp | 0.15 | 0 stars, 0 forks — solana blinks |
| github | ai | Sugusdaddy/solana-actions-blinks | 0.15 | 0 stars, 0 forks — Implementation of Solana Actions and Blinks protocol - Blockchain links that trig... |
| github | mobile | Vijaykv5/Interval | 0.15 | 0 stars, 0 forks — connect with your favourite creators through solana blinks |
| github | mobile | AaronTan11/solana-redpacket | 0.15 | 0 stars, 0 forks — Hongbao on Solana — send SOL/SPL tokens to groups via shareable links and Blinks |
| github | nft | peterwish1/GoldenCare-Raffle | 0.15 | 0 stars, 0 forks — Sistema de rifas benéficas con Solana Compressed NFTs para apoyo médico en Venezu... |
| github | nft | nayrbryanGaming/vibe | 0.15 | 0 stars, 0 forks — VIBE — mobile app implementing the SOLTAG Protocol, creating a real-world social ... |
| github | infra | Quiflern/Solcity | 0.15 | 0 stars, 0 forks — A decentralized customer loyalty platform built on Solana that enables businesses... |
| solana | infra | Priority Fee Pressure | 0.10 | Avg priority fee: 0 micro-lamports, max: 0 |

---
*Report generated by Solana Narrative Detection Tool v1.0 on 2026-03-28 11:12 UTC*