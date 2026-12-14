# B2B Outreach Automation Toolkit

Open-source templates and small utilities for small B2B export teams that
manage customer inquiries, follow-ups, and content operations with AI
assistance — without losing human review before anything is sent.

Maintained by Leo Liu. Built from real day-to-day export operations:
inquiry triage, follow-up queues, multilingual reply drafting, and
independent-site SEO checklists.

## What is inside

- `docs/workflow.md` — the human-in-the-loop workflow: collect, classify,
  draft, human approval, send, log, follow up.
- `templates/inquiry-followup.md` — reusable follow-up message structures
  (no customer data, no pricing).
- `templates/seo-checklist.md` — pre-publish SEO checklist for product pages.
- `scripts/csv_dedupe.py` — deduplicate a lead CSV by email domain and
  address, with a dry-run report.

## Principles

1. **Human approval first.** AI drafts; a person approves the exact text
   before sending.
2. **No secrets in the repo.** Tokens, customer lists, and price floors
   never belong in version control.
3. **Small, auditable steps.** Every automated action leaves a log entry a
   human can review.
4. **Respect platform rules.** Rate limits and messaging caps are part of
   the workflow, not obstacles to bypass.

## Quick start

```bash
python3 scripts/csv_dedupe.py leads.csv --dry-run
```

## Contributing

Issues and pull requests are welcome. See `CONTRIBUTING.md`.

## License

MIT — see `LICENSE`.
