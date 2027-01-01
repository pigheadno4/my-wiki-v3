---
title: "Stripe — Collect a bank account for Canadian pre-authorized debit payments"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-acss-debit]
canonical_url: "https://docs.stripe.com/financial-connections/acss-direct-debit-payments"
raw_files:
  - "stripe-financial-connections-acss-direct-debit-payments-2026-12-29.md"
---

## December 29, 2026 · Collect a bank account for Canadian pre-authorized debit payments

Stripe’s December 29, 2026 guide describes how accounts enabled for Canadian Financial Connections can instantly verify customers’ Canadian bank accounts for pre-authorized debit (PAD) payments or future use. Customers authenticate with their bank, but must also accept a PAD agreement before a debit.

- Set up Canadian PAD acceptance first and request Canadian Financial Connections access through your Stripe account team. Stripe collects and verifies bank details and collects the mandate in hosted flows such as Checkout and the Payment Element. Checkout supports `payment` and `setup` modes only for PAD.
- Set `payment_method_options.acss_debit.verification_method` on the PaymentIntent, SetupIntent or Checkout Session. The default `automatic` allows manual entry and microdeposit fallback. `instant` permits only Financial Connections. `microdeposits` permits only manual entry and microdeposit verification. For Checkout, use the Session’s `payment_method_options`, not `payment_intent_data`.
- For setup, specify `payment_method_options.acss_debit.currency` as `cad` or `usd`. For payments, set currency on the PaymentIntent or Checkout line items. Supply `payment_schedule` and `transaction_type` in the mandate options. Include `interval_description` for `interval` or `combined` and omit it for `sporadic`.
- For standalone collection, configure the intent first, then call `collectBankAccountForPayment` or `collectBankAccountForSetup` with `params.payment_method_type` set to `acss_debit` and the matching client secret. Handle the result and call `confirmAcssDebitPayment` or `confirmAcssDebitSetup`. Creating a PaymentMethod from a Financial Connections account ID alone collects no mandate. Verify the final asynchronous payment event before fulfillment.
- Explicit permission lists must include `payment_method`. Request only needed `balances`, `ownership` or `transactions` permissions and match each `prefetch` entry to a permission. Access depends on customer consent and account support. Verify webhook signatures before processing asynchronous data updates.
- After Financial Connections verification, expand the intent’s `payment_method` and read `payment_method.acss_debit.financial_connections_account`. For payment-mode Checkout, expand `payment_intent.payment_method`. Manual entry leaves the account ID null. Reuse saved details only for the same Customer and an authorized currency.

Evidence — [[raw/stripe-financial-connections-acss-direct-debit-payments-2026-12-29|Collect a bank account for Canadian pre-authorized debit payments, December 29]] · December 29, 2026, lines 7–23 for enablement and hosted verification, 25–34 for payment and setup variants, 36–58 for verification, currency and mandate options, 60–66 for standalone collection and confirmation, 68–98 for data permissions, 100–126 for account ID retrieval and manual entry, 128–134 for sandbox testing and fulfillment, and 136–146 for troubleshooting and reuse restrictions.

## Related

[[stripe]] · [[stripe-acss-debit]]

## Raw Sources

- [[raw/stripe-financial-connections-acss-direct-debit-payments-2026-12-29|December 29, 2026 · Collect a bank account for Canadian pre-authorized debit payments]]

