---
title: "Stripe — Revenue Recognition tax examples"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/examples/tax"
raw_files:
  - "stripe-revenue-recognition-examples-tax-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 Revenue Recognition guide illustrated how tax exemptions, inclusive and exclusive tax rates, and invoicing across accounting periods affected revenue, cash, tax liability and unbilled receivables.

## Key takeaways and detail locators

- Unless otherwise stated, the examples recognized revenue in whole-day increments, the documented default. Settings also allowed recognition by the second or month. All examples began January 1 at 00:00:00 UTC and assumed invoice finalization and payment on the same day. Amounts below are in USD. (L9, L15, L28, L38, L54–56, L66–68)
- Neither `exempt` nor `reverse` status resulted in invoice tax. For a `reverse` customer with a 31.00 monthly subscription and a 10% inclusive rate, the January 1 invoice was 27.90. The journal debited Cash +27.90 and credited Revenue +27.90. (L13–20)
- For one month of service with a 10% inclusive rate and 34.10 due, the invoice item was added January 1. The journal debited Cash +34.10 and credited Revenue +31.00 and TaxLiability +3.10. (L24–34)
- For three months of service with a 10% inclusive rate and 100.00 due, the invoice item was added March 1. In January, February and March respectively, the table showed Revenue of -34.10, -30.80 and -31.00 and UnbilledAccountsReceivable of +34.10, +30.80 and -64.90. March also showed Cash +100.00, TaxLiability -10.00 and UnbilledVoids +5.90. (L36–46)
- The guide said Revenue Recognition reports could compute tax liability when invoices or line items had assigned tax rates. For a 31.00 monthly subscription with a 10% exclusive rate, 34.10 was due and the January table showed Revenue +31.00, Cash +34.10 and TaxLiability +3.10. With a 10% inclusive rate, 31.00 was due and the January table showed Revenue +27.90, Cash +31.00 and TaxLiability +3.10. These figures reflect the examples as displayed. (L48–74)

> [!warning] Contradiction
> **Default timing.** The November 7, 2026 [[source-stripe-revenue-recognition-get-started|setup guide]] describes recognition by the second as the default for simple Stripe Billing subscriptions. The [[source-stripe-revenue-recognition-revenue-settings|settings guide]] and [[source-stripe-revenue-recognition-examples|examples overview]] describe daily amortization as the default. The guides do not explain whether the difference is specific to those subscriptions.

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-examples-tax-2026-11-07|revenue-recognition/examples/tax · 2026-11-07]]
