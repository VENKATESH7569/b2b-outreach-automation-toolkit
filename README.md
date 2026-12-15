# B2B Outreach Automation Toolkit

English | [简体中文](README.zh-CN.md)

[![tests](https://github.com/poalrleo/b2b-outreach-automation-toolkit/actions/workflows/tests.yml/badge.svg)](https://github.com/poalrleo/b2b-outreach-automation-toolkit/actions/workflows/tests.yml)

Open-source templates and small utilities for small B2B export teams that
manage customer inquiries, follow-ups, and content operations with AI
assistance — without losing human review before anything is sent.

Maintained by Leo Liu. Built from real day-to-day export operations:
inquiry triage, follow-up queues, multilingual reply drafting, and
independent-site SEO checklists.

## What is inside

- `docs/workflow.md` — the human-in-the-loop workflow: collect, classify,
  draft, human approval, send, log, follow up.
- `templates/first-touch-email.md` — first-touch email structure with a
  pre-send checklist.
- `templates/follow-up-cadence.md` — a day 0 / 3 / 10 follow-up rhythm
  that stops on any reply.
- `templates/inquiry-followup.md` — reusable follow-up message structures
  (no customer data, no pricing).
- `templates/lead-fields.md` — a minimal lead CSV schema, with
  `templates/leads-template.csv` to copy.
- `templates/seo-checklist.md` — pre-publish SEO checklist for product pages.
- `scripts/csv_dedupe.py` — deduplicate a lead CSV by email address, or
  by email domain with `--by domain`, with a dry-run report.
  Use `--report removed.csv` to save the original dropped rows separately.
  Keep that file private like the input. Dry runs write neither file.
  `--validate-email` flags blank fields and common format mistakes by
  record number (first data row is 1) on stderr. It does not check delivery
  or change which rows are kept.
- `examples/leads.csv` — fictional sample data to try the script on.

## Principles

1. **Human approval first.** AI drafts; a person approves the exact text
   before sending.
2. **No secrets in the repo.** Tokens, customer lists, and price floors
   never belong in version control.
3. **Small, auditable steps.** Every automated action leaves a log entry a
   human can review.
4. **Respect platform rules.** Rate limits and messaging caps are part of
   the workflow, not obstacles to bypass.

## Who this is for

Small export or B2B teams that manage inquiries and follow-ups with AI
assistance but keep a human approving every message before it sends.

It is **not** a bulk-mailing or scraping tool: there is no sender, no
contact harvesting, and nothing here bypasses platform rules or sending
limits.

## Quick start

Try it on the fictional sample data (5 rows, one duplicate address):

```bash
python3 scripts/csv_dedupe.py examples/leads.csv --dry-run
# total=5 kept=4 duplicates=1

python3 scripts/csv_dedupe.py examples/leads.csv --by domain --dry-run
# total=5 kept=3 duplicates=2
```

Run the tests with `python3 -m unittest discover tests`.

## Contributing

Issues and pull requests are welcome. See `CONTRIBUTING.md`.

## License

MIT — see `LICENSE`.
