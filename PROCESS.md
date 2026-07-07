# Process Documentation — How I Work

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
