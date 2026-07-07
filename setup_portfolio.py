"""
Portfolio Setup Script — Fayzur Rahman
Run this script inside an EMPTY folder called 'portfolio' on your Desktop.
It will create the complete folder structure and all files needed for GitHub Pages.

Usage (Windows Command Prompt):
    cd %USERPROFILE%\\Desktop\\portfolio
    python setup_portfolio.py

After running:
    1. Copy your Liverpool xlsx file into the folder (rename to Liverpool_Wirral_Analysis_ANONYMIZED.xlsx)
    2. Copy the two PNG files (speed_improvement.png, agent_stack_diagram.png) into portfolio_assets/
    3. Then follow Step 7 to push to GitHub
"""

import os
from pathlib import Path

ROOT = Path.cwd()

# ==================== FOLDER STRUCTURE ====================
FOLDERS = [
    "portfolio_assets",
    "prompt_library/property_research",
    "prompt_library/content_production",
    "prompt_library/agent_operations",
    "prompt_library/admin_workflow",
    "content_samples",
    "case_study",
]

# ==================== FILES ====================
FILES = {}

# ---------- README.md (main) ----------
FILES["README.md"] = """# Fayzur Rahman — Portfolio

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
"""

# ---------- PROCESS.md (placeholder) ----------
FILES["PROCESS.md"] = """# Process Documentation — How I Work

End-to-end methodology across four workflow domains.

> **Note:** This document will be populated with detailed process flows. Placeholders below show the structure; full content will be added in Step 4 of the portfolio build.

---

## 1. How I Approach a UK Property Deal

### Sourcing → Screening → Due Diligence → BRRR → Bid Recommendation

**Sourcing:**
- Scan auction portals (Rightmove Auctions, Auction House UK, etc.) and agency listings across target postcodes
- Filter by guide price band, property type, auction date proximity
- Output: raw property list with URLs

**Screening:**
- Apply investment criteria: target yield, target equity position, max purchase price
- Reverse-engineer from ARV (After-Repair Value) using comparable sold evidence
- Output: shortlist of properties worth deep analysis

**Due Diligence:**
- Title check (HM Land Registry)
- Tenure verification (freehold vs leasehold, years remaining if leasehold)
- Auction legal pack review — search for short leases, unregulated charges, structural issues, planning risks
- Output: written due-diligence report with risk flags and go/no-go recommendation

**BRRR Calculation:**
- ARV → Refinance ceiling (75% LTV) → Target equity → Total project budget
- Subtract buying costs (SDLT, solicitor, searches, RICS, land reg) and refurb budget
- Output: Max Purchase Price

**Bid Logic:**
- Guide Price (auctioneer's floor)
- Max Offer (financial break-even)
- Logical Bid (Max Offer minus £3,000 safety buffer)
- Target Bid (strategic position within bidding room)
- Ceiling Bid (absolute maximum, equals Max Offer)
- Bidding Room (Max Offer minus Guide Price)

---

## 2. How I Use AI Agents for Property Research

### Local Agent Stack — OpenClaw + AutoClaw + Hermes Agent

**Workflow:**
1. Operator sends property URL via WhatsApp/Telegram to OpenClaw
2. OpenClaw dispatches task to AutoClaw (browser automation) — fetch listing details, photos, comparable evidence
3. Hermes Agent (with persistent memory) runs due-diligence checklist using skill files from previous properties
4. Results consolidated into Excel report
5. Final recommendation sent back to operator via WhatsApp/Telegram

**Speed optimization:**
- Hermes persistent memory: skill files reused across properties (no re-prompting for known patterns)
- Multi-model orchestration: GLM-5.2 for analysis, Gemini for vision (photo review), Owl-2 for multimodal reasoning
- AutoGLM browser automation: removes manual listing scrape time

**Result:** Per-property research time compressed from 2-3 hours → 45-60 minutes (67% reduction in first working week).

---

## 3. How I Produce B2B Content

### Persona Design → Prompt Library → Voice Consistency → Publish

**Persona Design:**
- Identify target reader (e.g., "Fashion buyer at mid-size retailer, 5-10 years experience, cynical, time-pressured")
- Define voice attributes (e.g., "cynical veteran, short sentences, engagement-driven CTA, no hype")
- Document in prompt library as reusable system prompt

**Prompt Library:**
- Persona prompt (system prompt with voice constraints)
- Hook generator (5 hook types: question, bold claim, anecdote, stat, contrarian)
- Voice consistency checker (verifies post matches persona)
- Series planner (3-5 post arcs around a theme)

**Voice Consistency:**
- Every post checked against persona before publish
- Variations across posts: alternating hook types, varying length, alternating first/third person

**Publish:**
- LinkedIn (primary)
- Cross-post to Twitter/X (condensed)
- Track engagement metrics weekly

---

## 4. How I Manage a Remote UK Principal

### Time-Zone Strategy → Async Reporting → Decision Documentation

**Time-Zone Strategy:**
- Principal in UK (GMT/BST), I'm in Dhaka (BST/+6)
- 5-hour overlap: 1pm-6pm UK time = 6pm-11pm Dhaka time
- Morning Dhaka = independent deep work (no meetings)
- Evening Dhaka = synchronous communication window

**Async Reporting:**
- Daily morning summary (WhatsApp): yesterday's output, today's plan, blockers
- Weekly summary (Excel): properties analyzed, marketing outputs, admin status
- Decision log (Notion): every principal decision recorded with date, context, rationale

**Decision Documentation:**
- For every property: written recommendation with risk flags
- For every content piece: persona, hook, voice choice, what worked/didn't
- For every admin action: timestamp, action taken, principal awareness status

---

## Methodology Sources

- HMRC SDLT rules (additional property rates, post-April 2025)
- Auction legal pack review practice (auctionproperty.co.uk, Talbots Law guidance)
- BRRR reverse-engineering from ARV (industry standard, adapted to UK auction context)
- Hermes Agent skill file format (Nous Research documentation)
- OpenClaw plugin architecture (openclaw.ai documentation)
"""

# ---------- prompt_library/README.md ----------
FILES["prompt_library/README.md"] = """# Prompt Library

Reusable AI prompts across four workflow domains. Each prompt file follows the same template:

```
# [Prompt Name]

## What it does
[1-2 sentence summary of the prompt's purpose]

## When to use it
[Specific trigger — e.g., "When screening a new Rightmove listing for BRRR feasibility"]

## The prompt
[Full prompt text, copy-pasteable]

## Example output
[Sample of what the AI produces when given this prompt]

## Failure modes
[When this prompt breaks — e.g., "Fails on leasehold properties with short leases under 80 years"]

## Iteration notes
[How you've tuned this prompt over time]
```

## Folder structure

| Folder | Prompts |
|--------|---------|
| `property_research/` | Listing scan, BRRR feasibility, legal pack review, reverse-engineering calc, area screening |
| `content_production/` | Persona design, post drafting, voice consistency check, series planning |
| `agent_operations/` | Hermes skill file template, agent handoff protocol, error recovery, context propagation |
| `admin_workflow/` | Excel report generation, email drafting, calendar sync |

## File naming convention

Use `snake_case.md` with descriptive names:
- `listing_scan_rightmove.md`
- `brrr_feasibility_calc.md`
- `legal_pack_review.md`
- `persona_design_apparel_buyer.md`

## Status

- [ ] Property research prompts (target: 4-5)
- [ ] Content production prompts (target: 3-4)
- [ ] Agent operations prompts (target: 2-3)
- [ ] Admin workflow prompts (target: 1-2)

Total target: 10-15 prompts.
"""

# ---------- prompt_library templates ----------
PROMPT_TEMPLATE = """# [PROMPT NAME — e.g., Rightmove Listing Scanner]

## What it does
[1-2 sentence summary]

## When to use it
[Specific trigger — e.g., "When screening a new Rightmove listing for BRRR feasibility"]

## The prompt
```
[PASTE YOUR ACTUAL PROMPT HERE]
```

## Example output
```
[PASTE A SAMPLE OF WHAT THE AI PRODUCES]
```

## Failure modes
- [When does this prompt produce wrong output?]
- [What inputs break it?]

## Iteration notes
- [What changes have you made to this prompt over time?]
- [Why?]

---
**Tags:** #property #brrr #screening
**Model tested on:** GLM-5.2 / Gemini / Owl-2
**Last updated:** [DATE]
"""

FILES["prompt_library/property_research/_TEMPLATE.md"] = PROMPT_TEMPLATE
FILES["prompt_library/content_production/_TEMPLATE.md"] = PROMPT_TEMPLATE
FILES["prompt_library/agent_operations/_TEMPLATE.md"] = PROMPT_TEMPLATE
FILES["prompt_library/admin_workflow/_TEMPLATE.md"] = PROMPT_TEMPLATE

# ---------- content_samples/README.md ----------
FILES["content_samples/README.md"] = """# Content Samples — B2B Apparel Sourcing

LinkedIn post series produced for an apparel buying house audience. Each post is preserved with its production metadata so a reviewer can see the design intent, not just the output.

## Sample file convention

Each post lives as a separate Markdown file named `post_NNN_<topic>.md`:

```
post_001_sample_delay_chasing.md
post_002_buyers_awake_night.md
post_003_followup_wasted_week.md
post_004_sample_box_wrong.md
post_005_innovation_dies_dev.md
```

## Each sample file contains

```markdown
# Post [NNN]: [Title]

## Metadata
- Published: [Date]
- Platform: LinkedIn
- Target persona: [Fashion buyer / Sourcing manager / Apparel production professional]
- Voice: [Cynical veteran / Mentor / Contrarian / Data-driven]
- Hook type: [Question / Bold claim / Anecdote / Stat]

## Post text
[Full post text, preserved as published]

## Screenshot
[Link to PNG screenshot — store in /screenshots folder]

## What worked
- [Specific line or choice that landed]

## What didn't
- [Specific weakness — e.g., generic "I've been on both sides"]

## Engagement (if available)
- Likes: [N]
- Comments: [N]
- Reposts: [N]
- DMs triggered: [N if tracked]
```

## Status

- [ ] Post 001 — sample delay chasing
- [ ] Post 002 — buyers awake at night
- [ ] Post 003 — followup wasted week
- [ ] Post 004 — sample box wrong
- [ ] Post 005 — innovation dies in dev
- [ ] Post 006 — [your choice]
- [ ] Post 007 — [your choice]

Target: 5-7 posts showcasing at least 3 different voices (not all same template).
"""

FILES["content_samples/_TEMPLATE.md"] = """# Post [NNN]: [TITLE]

## Metadata
- **Published:** [DATE]
- **Platform:** LinkedIn
- **Target persona:** [Fashion buyer / Sourcing manager / Apparel production professional]
- **Voice:** [Cynical veteran / Mentor / Contrarian / Data-driven]
- **Hook type:** [Question / Bold claim / Anecdote / Stat]

## Post text

[PASTE FULL POST TEXT HERE — preserve as published]

## Screenshot

[Place screenshot at `screenshots/post_NNN.png` and link here:]

![Post screenshot](screenshots/post_NNN.png)

## What worked
- [Specific line or choice that landed]
- [Specific design decision that paid off]

## What didn't
- [Specific weakness — e.g., vague "I've been on both sides"]
- [Specific structural choice that didn't pay off]

## Engagement (if tracked)
- Likes: [N]
- Comments: [N]
- Reposts: [N]
- DMs triggered: [N]

## Lessons for next post
- [What did you learn from this one that informs the next?]

---
**Series:** Apparel Sourcing Pain Points
**Persona:** Fashion buyer (mid-level, 5-10 years experience)
**Published by:** Ruhrose RBT (Apparel Buying House)
"""

# ---------- case_study/README.md ----------
FILES["case_study/README.md"] = """# Case Study — Single Property Deep-Dive

A one-page end-to-end analysis of a single UK property, demonstrating the full workflow from listing to recommendation. This is the artifact a hiring manager will read to judge judgment, not just calculation.

## Pick one property

Choose one from `Liverpool_Wirral_Analysis_ANONYMIZED.xlsx` — preferably from the **Biddable Auctions** sheet (12 candidates available). Recommended picks:

- **75 Marlborough Road, Tuebrook, Liverpool L13** — Guide £80,000, DUV £192,995, surplus £65k+
- **Sandy Grove, Liverpool, L13** — Guide £115,000, DUV £224,500
- **12 Sulby Avenue, Tuebrook, Liverpool L13** — Guide £75,000, DUV £154,500

## Case study structure

```markdown
# Case Study: 75 Marlborough Road, Tuebrook, Liverpool L13

## 1. Listing snapshot
- Address: 75 Marlborough Road, Tuebrook, Liverpool L13
- Source: [Rightmove / Auction portal]
- Guide price: £80,000
- Beds: 4
- Tenure: [Freehold / Leasehold — years remaining]
- Auction date: [DATE]

## 2. Why I shortlisted it
- [2-3 specific reasons — price band, location signal, condition indicator]

## 3. Sourcing logic
- Target area fit: [Liverpool L13 — why this postcode?]
- Strategy: [BRRR / Hold / Flip]
- Comparable evidence: [3-5 nearby sold prices]

## 4. Legal pack review
- Tenure confirmed: [Freehold / Leasehold with X years]
- Risks flagged:
  - [Risk 1 — e.g., short lease]
  - [Risk 2 — e.g., unregulated charges]
  - [Risk 3 — e.g., structural issue]
- Title issues: [none / specific issue]

## 5. BRRR reverse-engineering calculation
- After-Repair Value (ARV): £192,995
- Target equity position: 25% = £48,249
- Refinance ceiling (75% LTV): £144,746
- Total project budget (refinance ceiling - target equity): £96,497
- Buying costs (SDLT + solicitor + searches + RICS + land reg): £5,095
- Refurb budget: [calculated]
- **Max Purchase Price: [calculated]**
- Bidding Room (Max Purchase Price - Guide Price): [calculated]

## 6. Bid logic
- Guide Price: £80,000
- Max Offer: [calculated]
- Logical Bid (Max - £3,000 buffer): [calculated]
- Target Bid: [calculated]
- Ceiling Bid: [equals Max Offer]
- **Recommendation: [Bid / Negotiate / Reject]**

## 7. Risk flags
- [Risk 1 with mitigation]
- [Risk 2 with mitigation]
- [Risk 3 with mitigation]

## 8. Final recommendation
One paragraph: should the principal bid, and at what level, with what conditions?

## 9. What I would do differently
Honest self-critique — what would you change if you re-ran this analysis?

---
**Property:** [address]
**Analyst:** Fayzur Rahman
**Date of analysis:** [DATE]
**Sources:** Rightmove, HM Land Registry, auction legal pack
```

## Status

- [ ] Property picked
- [ ] Sections 1-9 drafted
- [ ] Reviewed
- [ ] Saved as `case_study.md` in this folder
"""

# ---------- case_study/case_study.md (placeholder) ----------
FILES["case_study/case_study.md"] = """# Case Study: [PROPERTY ADDRESS]

> **Placeholder** — full case study to be drafted in Step 6 of portfolio build.

## 1. Listing snapshot
- Address: [TO BE FILLED]
- Source: [Rightmove / Auction portal]
- Guide price: [TO BE FILLED]
- Beds: [TO BE FILLED]
- Tenure: [TO BE FILLED]
- Auction date: [TO BE FILLED]

## 2. Why I shortlisted it
[TO BE FILLED]

## 3. Sourcing logic
[TO BE FILLED]

## 4. Legal pack review
[TO BE FILLED]

## 5. BRRR reverse-engineering calculation
[TO BE FILLED]

## 6. Bid logic
[TO BE FILLED]

## 7. Risk flags
[TO BE FILLED]

## 8. Final recommendation
[TO BE FILLED]

## 9. What I would do differently
[TO BE FILLED]

---
**Property:** [TO BE FILLED]
**Analyst:** Fayzur Rahman
**Date of analysis:** [TO BE FILLED]
**Sources:** Rightmove, HM Land Registry, auction legal pack
"""

# ---------- portfolio_assets/README.md ----------
FILES["portfolio_assets/README.md"] = """# Portfolio Assets — Visualizations

Diagram and chart images embedded in `README.md` and `PROCESS.md`.

## Files

| File | Used in | Description |
|------|---------|-------------|
| `speed_improvement.png` | README.md, PROCESS.md | Throughput curve — 165 min → 55 min per property over 5 working days |
| `agent_stack_diagram.png` | README.md, PROCESS.md | 4-layer architecture — Operator → Agents → LLMs → Outputs |

## Adding new assets

If you produce more visualizations later (e.g., pipeline funnel, sample quality chart), place them here and reference from README.md.

## Source code

The Python script that generated these PNGs is preserved at:
`scripts/build_portfolio_assets.py`

If you need to regenerate or modify, edit colors/values there and re-run.
"""


# ==================== CREATE FOLDERS AND FILES ====================

def main():
    print(f"Setting up portfolio in: {ROOT}")
    print()

    # Create folders
    for folder in FOLDERS:
        folder_path = ROOT / folder
        folder_path.mkdir(parents=True, exist_ok=True)
        print(f"[FOLDER] {folder}/")

    print()

    # Create files
    for filepath, content in FILES.items():
        full_path = ROOT / filepath
        full_path.parent.mkdir(parents=True, exist_ok=True)
        full_path.write_text(content, encoding="utf-8")
        print(f"[FILE]   {filepath}  ({len(content):,} bytes)")

    print()
    print("=" * 60)
    print("FOLDER STRUCTURE CREATED SUCCESSFULLY")
    print("=" * 60)
    print()
    print("What you need to do next:")
    print()
    print("1. Copy your Liverpool xlsx file into this folder")
    print("   Rename it to: Liverpool_Wirral_Analysis_ANONYMIZED.xlsx")
    print()
    print("2. Download the two PNG files I shared and place them in:")
    print("   portfolio_assets/speed_improvement.png")
    print("   portfolio_assets/agent_stack_diagram.png")
    print()
    print("3. Verify with: dir /s /b")
    print()
    print("4. Then continue with Step 7 (Git init + push to GitHub)")


if __name__ == "__main__":
    main()
