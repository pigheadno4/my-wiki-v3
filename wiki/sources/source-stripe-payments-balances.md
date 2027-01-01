---
title: "Stripe — Balances and settlement time"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/balances"
raw_files:
  - "stripe-payments-balances-2026-12-29.md"
  - "stripe-payments-balances-2026-11-07.md"
tags: [stripe, payouts]
---

## December 29, 2026 · Balances and settlement time

Estimate when Stripe funds become available separately from when the first payout completes. New accounts start on initial settlement timing and move automatically to a listed default only when they qualify.

- Funds move from `pending` to `available` at each balance transaction’s `available_on` time. Settlement varies by country and payment method. Pending funds generally cannot be withdrawn or spent, though eligible users can access card proceeds through Instant Payouts after a successful charge.
- Risk criteria can prevent a switch to default settlement timing. The separately scheduled first payout typically completes within 7–14 days after the first live payment, depending on industry, country and risk level.
- Stripe recommends a minimum balance for automatic payouts to help cover refunds, fees and chargebacks and reduce the risk of paused payouts or automatic debits to external accounts.

On November 7, 2026, lines 67–71 tied initial settlement timing to the first payout and default timing to subsequent payouts, subject to risk criteria. On December 29, 2026, lines 67–71 describe an automatic switch when the account qualifies and a default is listed. They separately explain first payout scheduling. Use account qualification instead of payout count to determine when to apply the default. The country and payment method timings are unchanged (November 7, lines 73–138 and December 29, lines 73–135).

Evidence — [[raw/stripe-payments-balances-2026-12-29|Balances and settlement time, December 29]] · December 29, 2026, `Settlement timing by country`, lines 67–71, and `Country and settlement timing`, lines 73–121. See `Balance states`, lines 31–45, for transaction availability and `Settlement time by payment method`, lines 123–135, for bank payments.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide explains how funds move from pending to available in a Stripe account, how settlement timing varies by country and payment method, and how businesses can manage negative balance risk. It distinguishes restricted reserves, dedicated refund and dispute funds, and US and UK financial accounts. It also covers faster ACH settlement and immediate access to card proceeds for eligible businesses.

## Key takeaways and detail locators

- **Balance types** — Under `## Balance types`, the payments balance receives customer charges and covers refunds and disputes. Businesses can separately fund a refunds and disputes balance through an external top-up. Stripe may create a reserve for expected refunds or disputes, preventing payouts and transfers of those funds until the hold ends. Connect and Issuing balances require onboarding to their respective products.
- **Financial accounts** — Under `### Financial account (US and UK only)`, financial accounts can hold USD, GBP or EUR and receive payment earnings or external bank top-ups. They support sending money, card spending and instant currency conversion. Under `### Available`, eligible US businesses receive payment proceeds in their financial account and need bank account information only for external payouts.
- **Fund availability** — Under `## Balance states`, `### Pending` and `### Available`, each balance transaction moves from `pending` to `available` at its `available_on` time. Pending funds generally cannot be withdrawn or spent. Available funds can cover bank payouts, refunds, transfers and other debits. `## Settlement time` measures the interval from payment or funding to availability in the Stripe balance.
- **Counting days** — Under `### Definition of days`, calendar days include weekends and holidays. Business days count working days, typically Monday through Friday, excluding public holidays. For a Saturday charge, Saturday is day 0 under calendar counting and the following Monday is day 0 in the guide’s business-day example.
- **Country schedules** — Under `### Settlement timing by country` and `### Country and settlement timing`, initial timing applies to the first payout and default timing to subsequent payouts. Risk criteria can prevent the switch to default timing. The country table distinguishes calendar and business days, including separate Brazilian timings for international charges and Boleto or Pix, and Indian timings for domestic and international charges. A dash supplies no separate default value.
- **Bank payment methods** — Under `### Settlement time by payment method`, bank payments typically settle more slowly than cards because of banking systems and greater return or reversal risk. The table lists 2 business days for AU and NZ BECS Direct Debit, 4 for ACH Debit and Bacs Direct Debit, 5 for Canadian PAD and USD Bank Transfers, and 6 for SEPA Direct Debit.
- **Faster access** — Under `## Accelerate settlement timing`, availability depends on location and eligibility. `### 2-day ACH settlement` describes a reduction from 4 to 2 business days from payment creation for eligible US businesses. `### Instant Payouts` describes immediate access to funds following a successful card charge for eligible users.
- **Managing negative balances** — Under `## Best practices for balance management`, Stripe recommends a minimum balance for automatic payouts to help cover refunds, fees and chargebacks and avoid paused payouts or automatic debits to external accounts. It also recommends considering manual or monthly automatic payouts to retain funds for fees that may be debited daily or monthly.

## Related

- [[stripe]]
- [[stripe-payouts]]

## Raw Sources

- [[raw/stripe-payments-balances-2026-12-29|December 29, 2026 · Balances and settlement time]]

- [[raw/stripe-payments-balances-2026-11-07|payments/balances · 2026-11-07]]
