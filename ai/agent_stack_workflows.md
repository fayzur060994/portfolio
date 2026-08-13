# AI Agent Stack — Architecture & Workflows

Local-first agent orchestration on Windows. No cloud control plane — only LLM API calls go out.

---

## The Stack

| Layer | Tool | Role |
|-------|------|------|
| Orchestrator | OpenClaw (openclaw.ai) | Task routing, sessions, WhatsApp/Telegram/IM integration |
| Browser automation | AutoClaw by Zhipu AI | AutoGLM extension — scrapes listings, fills forms, reads pages |
| Memory & skills | Hermes Agent (Nous Research) | Persistent memory, auto-generated skill files, sandboxed execution |
| LLM backends | GLM, Gemini, Owl-2 | Analysis, vision (photo review), multimodal reasoning |

## Workflow — Property Research

1. Operator sends property URL via WhatsApp → OpenClaw
2. OpenClaw dispatches to AutoClaw → fetch listing, photos, comps
3. Hermes runs due-diligence checklist from skill files
4. Results consolidated into Excel report
5. Recommendation sent back via WhatsApp

**Before:** 2-3 hours/property → **After:** 45-60 min (67% reduction in week one)

## Why Local-First

- Data stays on machine — client confidentiality (property research is sensitive)
- No per-seat SaaS lock-in — costs = LLM tokens only
- Full control of prompts, memory, and skill files

## Key Learnings

- **Skill files > re-prompting:** known patterns (SDLT bands, refurb bands) live in Hermes skills, not in every prompt
- **Multi-model routing:** GLM for analysis, Gemini for vision, Owl-2 for multimodal — each task gets its best model
- **Rate-limit discipline:** external APIs get batch + Retry-After handling
- **Error recovery protocol:** diagnose → fix → verify → escalate after 2 failures
