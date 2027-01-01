---
title: "Stripe — Supported endpoints"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-batch-jobs]
canonical_url: "https://docs.stripe.com/batch-api/supported-endpoints"
raw_files:
  - "stripe-batch-api-supported-endpoints-2026-12-29.md"
  - "stripe-batch-api-supported-endpoints-2026-11-07.md"
---

## December 29, 2026 · Supported endpoints

Choose one supported Stripe API endpoint per batch job and split larger workloads at that endpoint’s input line limit. The December 29, 2026 catalog sets a default of 2 million lines per job and lists lower maxima beside individual paths.

- Account updates allow 590,000 lines per job and account creation allows 700,000. Invoice creation allows 880,000, while each other listed invoice operation allows 500,000 (lines 17–18 and 76–81).
- Subscription creation, updates, migration and resumption each allow 500,000 lines. Cancellation allows 690,000 and pausing allows 740,000. Subscription schedules have separate limits (lines 132–146).
- Check the exact method and path. Updating a dispute at `/v1/disputes/:dispute` allows 650,000 lines, while the Issuing dispute update at `/v1/issuing/disputes/:dispute` has no lower maximum listed (lines 11, 54 and 171).

November 7, 2026 required one endpoint per job but gave no input line limits in this catalog (lines 7–146). December 29, 2026 retains that rule, adds the 2 million-line default and lower operation-specific maxima, and directs readers to split larger workloads across jobs (lines 9–18, 76–81 and 132–146).

The December catalog adds credit note voids and updates, customer tax ID creation and deletion, invoice creation, PaymentMethod creation and updates, Radar value list updates, subscription resumption, Tax reversal creation, Issuing card updates and dispute operations, and quote operations (November 7 lines 26–44, 66–76, 99–105 and 122–154 compared with December 29 lines 28–50, 72–90, 113–120 and 137–190). Entitlements and product feature documentation links changed while their methods and paths stayed the same (November 7 lines 55–56 and 89–90, December 29 lines 61–62 and 103–104). These edits do not establish when service support began or which accounts have access.

Evidence — [[raw/stripe-batch-api-supported-endpoints-2026-12-29|Supported endpoints, December 29]] · December 29, 2026, lines 7–11 cover endpoint selection and workload splitting. Lines 13–190 list methods, paths and lower maxima by resource, including Invoices and Payment Methods at lines 72–88, Subscription Schedules and Subscriptions at lines 128–146, Issuing at lines 165–172 and Quotes at lines 182–190.

## Related

[[stripe]] · [[stripe-batch-jobs]]

## Raw Sources

- [[raw/stripe-batch-api-supported-endpoints-2026-12-29|December 29, 2026 · Supported endpoints]]

- [[raw/stripe-batch-api-supported-endpoints-2026-11-07|Previous November 7 capture for comparison]]

