---
title: "Stripe — Fee credits"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-fee-credits"
raw_files:
  - "stripe-stripe-fee-credits-2026-12-29.md"
  - "stripe-stripe-fee-credits-2026-11-07.md"
tags: [stripe, fee-credits]
---

## December 29, 2026 · Stripe fee credits

Stripe fee credits offset eligible future fees automatically once activated. You can view credits across an organization’s accounts in the Dashboard, but activation requires an individual account.

- Check eligible products, amount and expiration on the credit details page and accept the terms to activate an inactive credit. Usage before activation is excluded even if billed later. Eligible usage attributed before expiration still qualifies if billed afterward. Stripe applies one credit per fee, prioritizing nearest expiration, then prepayments over incentives, then the smallest remaining balance. If no active credit remains, Stripe collects fees from the default payment method, typically the Stripe balance. (L9–33)
- Covering fees deducted directly from transactions, such as blended card fees, requires a one-time account opt-in to separately charged standalone fees under **Eligibility** → **Apply credits to more products**. This changes Dashboard and API presentation and may require custom report updates. (L35–50)

The November 7, 2026 guide went directly from the reconciliation heading to All Fees (L52–56). The December 29, 2026 guide adds Invoice history for viewing or downloading Stripe-issued invoices and credit notes, plus an organization-wide credit view with activation limited to individual accounts (L52–62). Application, eligibility and reconciliation instructions remained unchanged (November 7 L9–50, L54–124 and December 29 L9–50, L60–130).

Evidence — [[raw/stripe-stripe-fee-credits-2026-12-29|Stripe fee credits, December 29]] · December 29, 2026 L54–58 for Invoice history and organization access, L60–71 for All Fees and Credit Activity CSV, L73–99 for balance entries and L101–130 for reconciliation.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-stripe-fee-credits-2026-12-29|December 29, 2026 · Stripe fee credits]]

- [[raw/stripe-stripe-fee-credits-2026-11-07|stripe-fee-credits · 2026-11-07]]
