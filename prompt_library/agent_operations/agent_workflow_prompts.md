# Agent Operations Prompts

Prompts for running a local AI agent stack (OpenClaw + AutoClaw + Hermes).

---

## 1. Skill File Template (Hermes)

```
# [Skill Name]
## Trigger
When the user asks about [DOMAIN], load this skill.
## Procedure
1. Step one — [specific action]
2. Step two — [specific action]
## Reference
- Formulas/links used by this skill
## QC Checklist
- [ ] Check 1
- [ ] Check 2
```

## 2. Agent Handoff Protocol

```
You are handing off [TASK] from [AGENT A] to [AGENT B].
Include:
- What was done (with file paths)
- What is pending
- Known failure modes
- Next action for the receiving agent
Do NOT repeat work already completed.
```

## 3. Error Recovery Prompt

```
The agent failed at [STEP] with [ERROR]. Diagnose:
1. Root cause (config? data? permission? model?)
2. Fix options ranked by safety
3. Retry plan with verification step
4. If retry fails twice, escalate with full error context
Never silently retry destructive operations.
```

## 4. Batch Processing Coordinator

```
Process this batch of [N] items:
- Parallelize independent items (max 3 concurrent)
- Log each item: status (done/failed/skipped) + output path
- Aggregate into one summary table
- Rate-limit: respect 429/Retry-After on external APIs
```
