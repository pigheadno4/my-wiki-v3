---
title: "Stripe — Manage bank payment return risk"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-radar]
canonical_url: "https://docs.stripe.com/radar/transaction-risk-prevention/bank-payments"
raw_files:
  - "stripe-radar-transaction-risk-prevention-bank-payments-2026-12-29.md"
---

## December 29, 2026 · Manage bank payment return risk

Stripe’s December 29, 2026 private-preview guide describes how invited users can assess the risk that an individual bank debit will be returned for non-fraud reasons. Stripe can reroute ACH or SEPA Direct Debits before submission or flag submitted debits for review, while users processing ACH elsewhere receive recommendations to handle in their integrations.

- Stripe reviews intended use and can restrict or revoke access. Obtain approval before enrollment if you accept only bank payments at checkout or your business is primarily a consumer lender, a buy now, pay later provider, a residential landlord or property manager, or an employer making employment-related payment decisions.
- The independent `bank_initiated_return` and `fraudulent_dispute` signals each score a payment from 0 to 100. An unassessed signal has risk level `not_assessed` or `unknown`. Use bank return information only to manage individual debit risk. Use institution data to respond to specific incidents and avoid blanket rerouting.
- Never use any output from this feature to block or decline payments, make or inform decisions about eligibility for credit, housing, employment or insurance, or set or change customer rates, fees or terms. Never build or add to customer profiles, scores or datasets, or store or reuse scores or attributes to evaluate customers later. Do not share, sell or sublicense outputs or attributes to third parties for prohibited uses. Radar rejects block rules using `bank_initiated_return_score` or bank account attributes.
- Radar evaluates bank risk signals only in live mode. Backtest rules before activation. Stripe suggests 75 as a starting reroute threshold. The guide separately lists test fixtures.
- When Stripe reroutes a debit, it submits nothing to the bank and no funds move. The charge has `outcome.type=rerouted` and is final. You cannot retry that charge. The `PaymentIntent` returns to `requires_payment_method`. Ask the customer to pay another way and reconfirm the same `PaymentIntent` with the new payment method. Avoid automatically retrying the same bank account. For off-session payments or invoices, email the customer and check retry settings.
- In this private preview, Stripe-processed ACH and SEPA Direct Debits can enter manual review after submission. Review cannot hold the debit or prevent a subsequent return. Approving closes the review and leaves the payment in place. Refund an accepted payment to reverse it. The Payment Evaluations API does not recommend review.
- ACH `bank_connection_*` attributes require an associated Financial Connections account. Manual entry alone and SEPA do not qualify. Obtain customer consent and the relevant `balances` or `transactions` permission for balance-derived attributes or transaction freshness, then wait for successful retrieval before evaluation. Values can still be missing. Adding permissions requires customer reauthentication.
- Connect evaluates external charges only. Direct charges use only the collecting account’s rules. Destination charges and separate charges and transfers use only the platform’s rules. Connected accounts need full Stripe Dashboard access to define their own rules. For Express or no Dashboard access, the platform configures them through its Connect page.
- For externally processed ACH, act on the Payment Evaluations API recommendation. Bank return risk yields `continue` or `reroute`. A fraud-based `block` recommendation takes precedence. Report outcomes within four business days of evaluation. Supply a NACHA return code only for `failed` outcomes and repeat it on updates to avoid clearing it. If rerouting prevented an attempt, call `report_payment` without an outcome, then `report_payment_attempt_canceled` with `reason=rerouted` on the returned record. Stripe records its own payment outcomes automatically.
- The evaluation and reporting examples use `2026-12-16.preview` with `payment_evaluations_beta=v1`. The linked creation and outcome references specify `2026-08-26.preview`.

Evidence — [[raw/stripe-radar-transaction-risk-prevention-bank-payments-2026-12-29|Manage bank payment return risk, December 29]] · December 29, 2026, lines 7–46 for preview access, approval and prohibited uses, 48–93 for payment methods, processing routes and Connect, 95–204 for return codes and scores, 206–214 for reroute restrictions and charge finality, 216–240 for Financial Connections permissions, 242–264 for rule setup and live evaluation, 266–287 for PaymentIntent recovery and retry handling, 289–369 for API inputs and recommendations, 371–407 for outcome reporting, 409–432 for Dashboard analytics and test fixtures, and 434–480 for review rules, payment states and resolution.

## Related

[[stripe]] · [[stripe-radar]]

## Raw Sources

- [[raw/stripe-radar-transaction-risk-prevention-bank-payments-2026-12-29|December 29, 2026 · Manage bank payment return risk]]

