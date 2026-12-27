---
title: "Stripe — Fee credits"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-fee-credits"
raw_files:
  - "stripe-stripe-fee-credits-2026-11-07.md"
tags: [stripe, fee-credits]
---

## Overview

The November 7, 2026 guide described how Stripe applied credits to eligible future fees, how account holders could activate credits and expand product eligibility, and how to reconcile credit usage across fee and balance reports.

## Key takeaways and detail locators

- Stripe described its model as first-in, first-out. When multiple credits were active, it applied only one per fee, prioritizing the nearest expiration date, then prepayments over incentives, then the smallest remaining balance. (L13–19)
- Usage before activation was ineligible even if invoiced after activation. Eligible usage attributed before expiration still qualified if invoiced afterward. When credits ran out or expired and no other credit was active, Stripe automatically collected fees from the default payment method, typically the Stripe balance. (L21–23)
- Account holders could review each credit’s amount, expiration and eligible products on its Dashboard details page, accept terms and activate an inactive credit. Active credits applied automatically. Expired credits stopped covering new usage even if a balance remained. (L9, L25–37)
- Applying credits to fees deducted directly from transactions, such as blended card and local payment method fees, required conversion to separately charged standalone fees. The one-time account opt-in was under **Eligibility** → **Apply credits to more products**. An absent option could indicate prior opt-in or a product-specific credit. The change affected Dashboard and API presentation and could require custom report updates. (L39–50)
- For credit reconciliation, the guide recommended the All Fees report for itemized fees paid from the Stripe balance or credits. The `fee_credit_id` column identified the credit used without a report join. The credit details page also offered a usage summary and a Credit Activity CSV for each credit. (L54–65, L95–106)
- Only credits issued on or after April 2, 2026 appeared in the Balance Activity report and Balance Transactions API. Earlier credits had no balance activity entries. For qualifying credits, issuance produced a positive `fee_credit_funding` transaction and daily aggregated deductions produced negative `stripe_fee` transactions. Both used balance type `fee_credits`, with reporting categories `fee_credit_funding` and `fee`, respectively. (L67–93)
- To trace daily deductions to individual fees for qualifying credits, the guide directed readers to join Balance Activity and All Fees reports for the same period on `fee_transaction_id`. (L108–124)

## Related

- [[stripe]]
- [[stripe-fee-credits]]

## Raw Sources

- [[raw/stripe-stripe-fee-credits-2026-11-07|stripe-fee-credits · 2026-11-07]]
