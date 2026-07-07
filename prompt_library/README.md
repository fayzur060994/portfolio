# Prompt Library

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
