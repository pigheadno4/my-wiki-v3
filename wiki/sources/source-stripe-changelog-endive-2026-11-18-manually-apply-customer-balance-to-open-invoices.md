---
title: "Stripe — Adds support for manually applying a customer balance to an open invoice"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-customer-balance]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/manually-apply-customer-balance-to-open-invoices"
raw_files:
  - "stripe-changelog-endive-2026-11-18-manually-apply-customer-balance-to-open-invoices-2026-12-29.md"
---

## December 29, 2026 · Adds support for manually applying a customer balance to an open invoice

Stripe’s `2026-11-18.preview` release note documents how an integration can apply a customer’s available invoice credit to a chosen open invoice. Credit received after finalization can cover all or part of the outstanding amount without voiding and reissuing the invoice.

- When creating a customer balance transaction, set `type` to `applied_to_invoice` and supply the invoice ID in `applied_to_invoice.invoice`.
- Read `Invoice.customer_balance` for the amounts applied automatically at finalization, manually afterward and in total.
- Check the API version in Workbench. Upgrade to the corresponding preview SDK or, without an SDK, send `Stripe-Version: 2026-11-18.preview`. Upgrade webhook endpoint versions and test the integration, including Connect if used.
- The language-specific SDK instructions include a Workbench upgrade with a 72-hour rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-manually-apply-customer-balance-to-open-invoices-2026-12-29|Adds support for manually applying a customer balance to an open invoice, December 29]] · What’s new and Impact, lines 7–13. Changes, lines 15–71, lists REST and SDK fields. Upgrade, lines 73–161, gives REST instructions and individual SDK versions.

## Related

[[stripe]] · [[stripe-customer-balance]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-manually-apply-customer-balance-to-open-invoices-2026-12-29|December 29, 2026 · Adds support for manually applying a customer balance to an open invoice]]

