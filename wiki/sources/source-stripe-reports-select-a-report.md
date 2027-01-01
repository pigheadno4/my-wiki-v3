---
title: "Stripe — How to select a financial report"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/select-a-report"
raw_files:
  - "stripe-reports-select-a-report-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## Overview

The November 7, 2026 guide compared Balance, Payout reconciliation and Fees reports by financial task and reporting date. It explained how the accounting treatment of the Stripe balance affected report selection and illustrated how to reconcile activity, payouts and the ending balance across reports.

## Key takeaways and detail locators

- **Balance** suited bank-account accounting, monthly transaction history, category totals and payout lists. It recorded activity during the period and treated payouts as transfers between Stripe and the bank without matching them to specific payments. Users reconciled the balance at period end. (L13–16, L27–29)
- **Payout reconciliation** suited automatic payout plans where the Stripe balance served as a temporary clearing account. Users could match each settled payout to its batch of transactions. For instant payouts, users controlled timing and amount, so Stripe could not identify the included transactions. Users were responsible for reconciling them against transaction history. (L17–18, L31–35)
- Both reconciliation reports offered downloadable transaction history with custom metadata. The guide said Stripe did not support reconciliation of Stripe reports through third-party accounting tools. Most workflows did not require both reports. (L23–25, L39)
- **Reporting dates** determined which transactions fell within the period selected in the Dashboard or through API start and end dates. Balance used the balance transaction’s `created` date, except that automatic payouts affected the balance on `available_on`. Payout reconciliation used the automatic payout availability date, `automatic_payout_effective_at`. (L66–73, L76)
- **Fees** covered charges from Stripe, networks and external partners across products and services. Its date basis could be the balance change date, `balance_transaction_created`, or the date the fee was incurred, `incurred_at`. (L19, L74)
- **Worked example** used a new account on a two-day rolling payout schedule with five days of activity. For the 3rd–5th, the Balance summary showed 30 USD opening balance, +150 USD activity, −60 USD payouts and 120 USD ending balance. Payout reconciliation grouped transactions from the 1st–3rd into payouts made during the selected period. Its ending balance reconciliation covered the unpaid transactions from the 4th–5th, totaling 120 USD. (L41–64)

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-select-a-report-2026-11-07|reports/select-a-report · 2026-11-07]]
