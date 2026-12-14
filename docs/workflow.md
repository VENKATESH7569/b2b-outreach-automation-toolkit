# Human-in-the-loop outreach workflow

## Stages

1. **Collect** — new inquiries from marketplaces, email, and the website
   land in one queue with source and timestamp.
2. **Classify** — tag by product interest, quantity signal, country, and
   urgency. Duplicates are merged, never emailed twice.
3. **Draft** — AI prepares a reply in the buyer's language using approved
   product facts only.
4. **Approve** — a human reviews the exact draft. Nothing sends without
   this step.
5. **Send and log** — record what was sent, to whom, and when.
6. **Follow up** — scheduled reminders (for example day 3 and day 10) with
   a daily cap and minimum spacing between messages.

## Guardrails

- Daily sending caps and spacing to protect mailbox reputation.
- Bounce-rate monitoring; pause and clean the list when it spikes.
- No purchased contact lists; only publicly listed business contacts.
- Personal data stays in the CRM, never in this repository.
