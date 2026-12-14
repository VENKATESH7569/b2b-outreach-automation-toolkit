# Lead CSV field template

A minimal, CRM-agnostic schema for a lead list. Copy
`templates/leads-template.csv` as a starting point and keep real customer
data in your CRM — never commit it to a public repository.

| Field | Meaning | Example |
| --- | --- | --- |
| `company` | Company name | Acme Trading |
| `contact` | Contact person's name | Alice Example |
| `email` | Business email (dedupe key) | alice@acme.example |
| `country` | Market / country | US |
| `source` | Where the lead came from | website, marketplace, referral |
| `stage` | Pipeline stage | new, contacted, replied, quoted, closed |
| `next_follow_up` | Next follow-up date (YYYY-MM-DD) | 2026-12-20 |

Notes:

- One row per contact. Use `scripts/csv_dedupe.py` before importing a
  merged list so nobody gets emailed twice.
- `source` matters: only contact people through channels where reaching
  out is appropriate, and honour opt-outs immediately.
- Keep a daily sending cap and spacing between messages; see
  `docs/workflow.md`.
