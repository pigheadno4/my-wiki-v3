---
title: "Stripe — Adds support for submitting evidence to appeal dispute decisions"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-disputes]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/evidence-submission-appeal-dispute-decisions"
raw_files:
  - "stripe-changelog-endive-2026-10-28-evidence-submission-appeal-dispute-decisions-2026-12-29.md"
---

## December 29, 2026 · Adds support for submitting evidence to appeal dispute decisions

Stripe’s October 28, 2026 Endive release adds `evidence.appeal` to Dispute updates so API users can stage or submit evidence for eligible appeals. Submission requires `appeal_needs_response` and moves the dispute to `appeal_under_review`, locking the appeal evidence.

- Set `evidence.appeal.card.reason_for_filing` before submission. Optionally include up to five file IDs in `supporting_files`, uploaded with `purpose` set to `dispute_evidence`. Other dispute evidence cannot be updated during the appeal stage.
- Set `submit` to `false` to save the reason and files separately. Omitting `submit` or setting it to `true` submits immediately. Listen for `charge.dispute.updated` to track status changes and the evidence deadline.
- For `2026-10-28.endive`, upgrade to the corresponding SDK or send `Stripe-Version: 2026-10-28.endive` on direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if used.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-evidence-submission-appeal-dispute-decisions-2026-12-29|Adds support for submitting evidence to appeal dispute decisions, December 29]] · What’s new, lines 7–11. Impact, lines 13–21. Changes, lines 23–103. Upgrade, lines 105–193.

## Related

[[stripe]] · [[stripe-disputes]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-evidence-submission-appeal-dispute-decisions-2026-12-29|December 29, 2026 · Adds support for submitting evidence to appeal dispute decisions]]

