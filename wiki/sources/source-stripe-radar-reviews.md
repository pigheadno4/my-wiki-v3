---
title: "Stripe — Review Payments (Radar)"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-02
original_format: webpage
raw_files:
  - "stripe-changelog-clover-2025-09-30-radar-manual-review-enum-2026-11-07.md"
  - "stripe-changelog-basil-2025-07-30-add-new-enum-value-to-review-close-reasons-2026-11-07.md"
  - "stripe-api-radar-reviews-approve-2026-11-07.md"
  - "stripe-api-radar-reviews-object-2026-11-07.md"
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

- [[raw/stripe-api-radar-reviews-list-2026-11-07]] — List open Reviews newest first.

- [[raw/stripe-api-radar-reviews-retrieve-2026-11-07]] — Retrieve a Review by Review ID.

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

## Radar Review object API

The [2026-11-07 Review object reference](https://docs.stripe.com/api/radar/reviews/object) says `open: true` means the review needs action. `opened_reason` describes why it opened (`rule` or `manual`). `closed_reason` is null until closure. The combined `reason` describes why the review is currently open or closed. See lines 42–52 and 66–79 for the closure reason values, including `payment_never_settled`, `redacted`, and `acknowledged`.

The separate [2026-11-07 Reviews API family](https://docs.stripe.com/api/radar/reviews) lists five values for the closed Review object’s `reason` field in its `review.closed` section: `approved`, `disputed`, `refunded`, `refunded_as_fraud`, and `canceled` (family lines 23–24). The broader object enums do not establish whether the other closure reasons emit that event.

- [[raw/stripe-changelog-basil-2025-07-30-add-new-enum-to-payment-review-close-reason-2026-11-07]] — Basil Review closure-reason prose, no-impact REST row and separate Go Reason change.

`charge` and `payment_intent` are separately nullable and expandable. The non-live example shows an open Review with a PaymentIntent and a null Charge. `ip_address_location` approximates the payment location and attempts to identify the nearest population center. It should not be used as an address. Nullable `refund_signals` may indicate that the review should be prioritized and a refund considered (lines 9–26, 39–40, 57–61 and 75–85).

### July 2025 Radar Review closure reasons preview discrepancy

The direct REST upgrade for this changelog uses `Stripe-Version: 2025-07-30.preview` (July raw lines 69–78).

> [!warning] Contradiction
> The July preview prose describes adding `payment_never_settled` and `acknowledged` to `Review.closed_reason`. It defines `payment_never_settled` as automatic closure when the issuer bank declines the transaction that triggered the review, and `acknowledged` as closure by a user who reviewed the payment. The breaking-change explanation addresses integrations that handle only known enum cases. The Impact section specifically instructs integrations to handle `payment_never_settled`. (July raw lines 9–17.)
>
> The REST change table and SDK tables list removal of the `closed_reason` and `reason` fields, with language-specific names in some bindings. The capture supplies no response or event example to resolve whether the preview returns those fields or how a webhook represents either reason. (July raw lines 21–67.)

The November object and event references above and below retain their separately dated scopes.

### September 2025 Clover Radar Review closure reason enum

The September 30, 2025 Clover REST table adds `acknowledged` and `payment_never_settled` to `Review.closed_reason`. The first means a review was acknowledged and then closed. The second means it was closed because the payment never settled. Stripe gives asynchronous bank debit manual reviews as the reason for the additions and warns that handlers expecting only the previous values may break. The release gives no list of eligible bank debit methods, action endpoint, settlement timeout, or resulting event payload.

Python, PHP, Node.js, and Go list the new enum values. Ruby, Java, and .NET are marked unaffected in Changes. The direct API upgrade uses `Stripe-Version: 2025-09-30.clover`. The July preview discrepancy above remains scoped to that capture. See [[#Webhooks]] for the separate `review.closed` event and `reason` field evidence.

## Webhooks

- `review.opened` — payment added to review queue
- `review.closed` — review closed (includes `reason`)

- [[raw/stripe-api-radar-reviews-2026-11-07]] — Reviews API methods (lines 7–19). The closed Review object’s `reason` identifies why it closed (lines 21–27).

- [[source-stripe-radar-reviews#Approve a Radar review API]] — The Approve operation prose describes closure and removal from the open review list. The separate non-live response fixture shows the Review still open.

- [[source-stripe-radar-reviews#September 2025 Clover Radar Review closure reason enum]] — 2025-09-30.clover reference. Dated Review.closed_reason additions and developer compatibility scope.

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

- [[raw/stripe-changelog-clover-2025-09-30-radar-manual-review-enum-2026-11-07|September 30, 2025 Clover Radar Review closure reason changelog]]
- [[raw/stripe-changelog-basil-2025-07-30-add-new-enum-value-to-review-close-reasons-2026-11-07|July 30, 2025 Radar Review closure reasons preview changelog]]
- [[raw/stripe-api-radar-reviews-approve-2026-11-07|November Approve a Radar review API, 2026-11-07]]
- [[raw/stripe-api-radar-reviews-object-2026-11-07|November Radar Review object, 2026-11-07]]
- [[stripe-radar-reviews-2026]] — verbatim review payments guide (3 screenshots)
