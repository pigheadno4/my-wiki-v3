---
title: "Stripe — Adds failure details to payment records and payment attempt records"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payment-records]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/payment-record-failure-details"
raw_files:
  - "stripe-changelog-endive-2026-12-16-payment-record-failure-details-2026-12-29.md"
---

## December 29, 2026 · Adds failure details to payment records and payment attempt records

Stripe’s `2026-12-16.preview` release documents `failure_details` on each `PaymentAttemptRecord`, including attempts made through the Off-Session Payments API. `PaymentRecord.failure_details` reflects only the latest attempt, so inspect the earlier attempt’s record to diagnose a failure after a successful retry.

- Use `failure_details.code` as the primary reason and `message` for a description. The `type` and `decline_code` fields are available only in some cases. Even a card decline can lack a decline code. If the attempt didn’t fail, `failure_details` is null or omitted.
- Check the API version in Workbench. Upgrade to the corresponding SDK release or, without an SDK, send `Stripe-Version: 2026-12-16.preview`. Upgrade webhook endpoint versions and test the integration, including Connect if used. The language-specific instructions also direct developers to perform the upgrade in Workbench and describe a 72-hour rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-payment-record-failure-details-2026-12-29|Adds failure details to payment records and payment attempt records, December 29]] · What’s new, lines 9–16, and Impact, line 20. Changes, lines 22–70, lists REST and SDK field names. Upgrade, lines 72–160, gives the preview header, SDK versions and migration steps.

## Related

[[stripe]] · [[stripe-payment-records]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-payment-record-failure-details-2026-12-29|December 29, 2026 · Adds failure details to payment records and payment attempt records]]

