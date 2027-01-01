---
title: "Stripe — Review Payments (Radar)"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-01
original_format: webpage
raw_files:
  - "stripe-api-radar-reviews-approve-2026-11-07.md"
  - "stripe-radar-reviews-2026.md"
tags: [stripe, radar, reviews, fraud, smart-refunds, review-queue, fraud-teams]
---

## Summary

Radar for Fraud Teams manual review queue: examine elevated-risk payments, Smart Refunds recommendations, and assignment workflow. Webhooks: `review.opened` / `review.closed`.

## Payment Method Support for Review

Most Radar-supported PMs. **Cannot review**: ACH Direct Debit, SEPA Direct Debit.

## Review Queue

Two views:
- **List view**: risk level, customer name, payment method, amount/date/time
- **Detailed view**: risk insights (why Radar scored as it did), related payments (same email/IP/card); `J`/`K` keyboard navigation

Payments in review are typically already processed (unless capture-later flow).

## Smart Refunds (Fraud Teams)

Post-completion fraud protection — recommends refunds based on EFW/dispute likelihood:

| Confidence | Chance of EFW or dispute |
| --- | --- |
| Very high | 72% |
| High | 60% |
| Medium | 40% |
| Low | 30% |
| Very low | 15% |

## Actions

| Action | Effect |
| --- | --- |
| Approve | Close review; no payment change |
| Refund | Refund without fraud report (permanent) |
| Refund and report fraud | Refund + adds email + card fingerprint to block lists |

Disputed payment → review auto-closed.

### Approve a Radar review API

The [2026-11-07 Approve reference](https://docs.stripe.com/api/radar/reviews/approve) documents `POST /v1/reviews/{id}/approve` with a required Review ID. Its prose says approval closes the review and removes it from the review list. The documented return is the approved Review object (lines 5–7, 11–15 and 38–45).

> [!warning] Contradiction
> The non-live `2026-10-28.endive` response shows `open: true`, `closed_reason: null`, and `reason: rule`. It does not demonstrate the closure described in the same capture’s prose (lines 7 and 19–36).

See [[source-stripe-radar-reviews-auth-capture|Review and capture]] for the separate capture workflow and [[#Webhooks]] for review event navigation.

## Review Assignments

Self-assign to avoid duplicate work. Filter by owned/unassigned. Can't assign to other team members.

## Webhooks

- `review.opened` — payment added to review queue
- `review.closed` — review closed (includes `reason`)

## Best Practices

- Add metadata for context (Google Maps links to shipping address, order info)
- Don't add review bottleneck if no natural fulfillment delay
- Use risk insights + related payments for informed decisions
- Collect reviewer insights → translate into custom Radar rules

## Related Pages

- [[stripe-radar]] — concept page (updated with review queue)
- [[source-stripe-radar-risk-evaluation]] — risk levels that trigger review
- [[source-stripe-radar-risk-settings]] — risk controls that auto-place elevated payments in review

## Raw Sources

- [[raw/stripe-api-radar-reviews-approve-2026-11-07|November Approve a Radar review API, 2026-11-07]]
- [[stripe-radar-reviews-2026]] — verbatim review payments guide (3 screenshots)
