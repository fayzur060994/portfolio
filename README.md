# Fayzur Rahman — Portfolio

AI-augmented operations, research and marketing professional.
10+ years across premium retail sales, showroom operations, and B2B/B2C business development.
Currently operating local AI agent stacks for UK property research and B2B apparel-sourcing content production.

**Location:** Dhaka, Bangladesh (Principal based in UK)
**Target roles:** AI-augmented Operations, Research Operations, Property Analyst, Marketing Operations (Germany / EU)
**Contact:** sense060994@gmail.com | +880 1795-913204

---

## What's in this portfolio

| # | Artifact | What it proves |
|---|----------|----------------|
| 1 | `Liverpool_Wirral_Analysis_ANONYMIZED.xlsx` | Real UK property research output — 8 worksheets, 1,274 properties screened, financial modeling, bid logic |
| 2 | `prompt_library/` | 10-15 reusable prompts across property research, content production, agent operations, admin |
| 3 | `content_samples/` | 5-7 LinkedIn posts for B2B apparel audience with persona and voice metadata |
| 4 | `PROCESS.md` | End-to-end methodology — how I approach UK property, AI agents, content, and remote principal management |
| 5 | `case_study/case_study.md` | Single property deep-dive: sourcing → legal pack → BRRR → bid recommendation |
| 6 | `portfolio_assets/speed_improvement.png` | Throughput curve — 165 min → 55 min per property over 5 working days |
| 7 | `portfolio_assets/agent_stack_diagram.png` | Architecture — OpenClaw + AutoClaw + Hermes Agent + multi-model backends |

---

## 1. UK Property Deep-Dive — Liverpool & Wirral

**File:** `Liverpool_Wirral_Analysis_ANONYMIZED.xlsx`

A complete property investment analysis built across 5 working days for a UK-based investment principal. Anonymized for confidentiality — principal identity and live deal strategy removed. Property addresses are public Rightmove / auction portal listings.

### Pipeline

```
1,274 raw property records
        ↓ deduplication
    721 unique properties
        ↓ screening against investment criteria
     87 active analysis
        ↓
31 positive leads  |  11 negotiation targets  |  8 watchlist  |  3 rejects
        ↓ auction subset
30 auction candidates → 12 biddable / 18 rejected on guide price
```

### Worksheets

1. **Active Properties** — 87 properties with priority, postcode, status, target area
2. **Biddable Auctions** — 12 properties with guide, DUV, buying cost
3. **Rejected Auctions** — 18 properties with max offer, shortfall
4. **Buying Cost Breakdown** — per-property solicitor, searches, SDLT, RICS, land reg
5. **Polymath Analysis** — yield vs growth matrix per property
6. **Calc Reference** — every cost component itemized
7. **Bid Logic** — Guide / Max Offer / Logical Bid / Target Bid / Ceiling Bid / Bidding Room framework
8. **Market Notes** — data sources, methodology, decision summary, next steps

### Financial modeling

- HMRC SDLT (additional property rates, post-April 2025)
- Per-price-band buying costs (solicitor, searches, land reg, RICS)
- 75% LTV bridge finance stress at 15% annual
- ICR (Interest Coverage Ratio) stress at BTL rate 7.5% + 200bps
- BRRR reverse-engineering from ARV → Max Purchase Price

---

## 2. Speed Improvement

![Speed Improvement](portfolio_assets/speed_improvement.png)

Per-property research time dropped from 165 minutes (Day 1) to 55 minutes (Day 5) — a 67% reduction in the first working week. Achieved through prompt iteration, Hermes persistent memory skill-file reuse, and multi-agent workflow optimization.

---

## 3. AI Agent Stack

![Agent Stack](portfolio_assets/agent_stack_diagram.png)

Local-first agent orchestration on Windows. No cloud dependencies for agent control plane — only LLM API calls go out.

- **OpenClaw** (open-source, openclaw.ai) — orchestrator, runs locally, integrates with WhatsApp/Telegram/Discord
- **AutoClaw by Zhipu AI** (autoclaws.org) — one-click installer with Pony-Alpha-2 model and AutoGLM browser automation
- **Hermes Agent by Nous Research** (MIT-licensed, hermes-agent.nousresearch.com) — persistent memory, auto-generated skill files, multi-platform integration, sandboxed execution

**LLM backends:** GLM-5.2 (Zhipu AI), Gemini (Google), Owl-2 (multimodal) — multi-model orchestration across property research, content production, and admin workflows.

---

## 4. Prompt Library

**Folder:** `prompt_library/`

| Category | Prompts |
|----------|---------|
| `property_research/` | Listing scan, BRRR feasibility, legal pack review, reverse-engineering calc |
| `content_production/` | Persona design, post drafting, voice consistency check |
| `agent_operations/` | Hermes skill file template, agent handoff protocol, error recovery |
| `admin_workflow/` | Excel report generation, email drafting |

Each prompt file contains: prompt text, what it does, when to use it, example output, failure modes.

---

## 5. B2B Content Samples

**Folder:** `content_samples/`

LinkedIn post series produced for an apparel buying house audience — fashion buyers, sourcing managers, apparel production professionals. Each sample includes: post text, screenshot, target persona, voice choice, what worked, what didn't.

---

## 6. Process Documentation

**File:** `PROCESS.md`

End-to-end methodology covering:
- How I approach a UK property deal (sourcing → screening → due diligence → BRRR → bid recommendation)
- How I use AI agents for property research
- How I produce B2B content (persona design → prompt library → voice consistency → publish)
- How I manage a remote UK principal (time-zone strategy, async reporting, decision documentation)

---

## 7. Case Study — Single Property Deep-Dive

**File:** `case_study/case_study.md`

One property analyzed end-to-end in a single page: listing, sourcing logic, legal pack review, BRRR calculation, risk flags, final recommendation. Demonstrates judgment, not just calculation.

---

## About this portfolio

Built by Fayzur Rahman between July 2026. All artifacts are real work outputs, anonymized where required for client confidentiality. Property addresses are public Rightmove / auction portal listings. Financial methodologies are my own design, informed by HMRC SDLT rules (post-April 2025), auction legal pack review practice, and BRRR reverse-engineering from ARV.

**Source code:** This portfolio is published as a static GitHub Pages site. No backend, no analytics, no tracking.

**Last updated:** July 2026
