---
title: "Stripe Issuing Settlement Mastercard Support"
type: source
date_ingested: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/changelog/dahlia/2026-05-27/issuing-settlement-mastercard-support"
raw_files:
  - "stripe-changelog-dahlia-2026-05-27-issuing-settlement-mastercard-support-2026-11-07.md"
tags: [stripe, issuing, settlement, mastercard, api-preview]
---

## May 2026 preview Issuing Settlement Mastercard network

The May 27, 2026 preview adds `mastercard` to the Issuing Settlement object’s `network` enum alongside Visa and Maestro. Stripe describes Mastercard settlement reporting for externally funded Issuer Processor programs. The report can be used to confirm final amounts owed to Mastercard and reconcile totals to underlying transactions, disputes and fees.

Stripe calls this a breaking change for integrations that validate the enum against a fixed list. Handle `mastercard` in validators, network-dependent logic and display code. The REST table lists the addition on the Settlement object, and the direct REST upgrade uses `Stripe-Version: 2026-05-27.preview`.

The changelog says the enum is available for test-mode settlements in a sandbox. Its link labeled “creating test-mode settlements” points to an Issuing Authorization test-mode Create route (raw line 11). The note supplies no Settlement Create request shape, program enrollment rule, or observed settlement outcome.

- [[source-stripe-issuing-dispute-settlement-details]] — November 2026 Stripe guide — Dispute Settlement Details.

- [[source-stripe-issuing-processor-only-issuing]] — November 2026 Stripe guide — Processor-only Issuing.

- [[source-stripe-issuing-settlements]] — November 2026 Stripe guide — Settlements.

## Related Pages

- [[stripe-issuing#Authorizations and transactions]] — Related Issuing object and transaction routes.
- [[stripe-issuing#Testing and shipping]] — Separate sandbox helper context.
- [[stripe-index#Stripe API changelog navigation]] — Dated release lookup.
- [[stripe]] — Stripe company page.

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-05-27-issuing-settlement-mastercard-support-2026-11-07|May 2026 Issuing Settlement Mastercard support changelog]]
