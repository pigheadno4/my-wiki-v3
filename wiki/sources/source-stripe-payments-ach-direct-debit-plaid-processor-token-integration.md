---
title: "Stripe — Use Plaid processor tokens with ACH Direct Debit"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-ach-direct-debit]
canonical_url: "https://docs.stripe.com/payments/ach-direct-debit/plaid-processor-token-integration"
raw_files:
  - "stripe-payments-ach-direct-debit-plaid-processor-token-integration-2026-12-29.md"
---

## December 29, 2026 · Use Plaid processor tokens with ACH Direct Debit

The December 29, 2026 Stripe guide shows how to verify a customer’s US bank account through Plaid and use a processor token to initiate an ACH Direct Debit payment or save a PaymentMethod. The Stripe examples use API version `2026-10-28.preview` and cover customer-configured Accounts v2 and Customers v1.

- Configure Plaid Link for Auth, US accounts and single-account selection. Exchange the public token on your server and use the access token and selected account ID to create a token for processor `stripe`. Keep the Plaid secret, access token and processor token on the server and out of logs.
- For pending microdeposit or Database Auth verification, wait for Plaid verification webhooks before using the token with Stripe. With Instant Auth alone, a null `verification_status` lets you proceed immediately.
- Collect, store and manage customer mandates and provide Stripe with accurate, complete mandate information. PaymentIntent confirmation requires `mandate_data.customer_acceptance`. Set `setup_future_usage=off_session` to save the method with a payment, or omit it if saving is unnecessary. Use a SetupIntent to save without taking payment.
- Stripe retrieves bank details synchronously. For `plaid_invalid_token`, verify the token and retry. ACH payments complete asynchronously, so monitor payment status through webhooks and verify signatures. Processor tokens never expire and cannot be shared across Stripe accounts. Reuse the resulting PaymentMethod for future payments.
- Test with Plaid Sandbox and Stripe Sandboxes. Give each custom Plaid user one checking or savings account matching Stripe test numbers because the token endpoint cannot select an account. Use a non-OAuth institution for custom users.
- For Accounts v1 connected accounts, a platform may add a payout bank account with the token only if it has permission to create external accounts for that connected account.

Evidence — [[raw/stripe-payments-ach-direct-debit-plaid-processor-token-integration-2026-12-29|Use Plaid processor tokens with ACH Direct Debit, December 29]] · December 29, 2026 capture, lines 11–15 for credentials and environments, 17–81 for Plaid Link and server-side token exchange, 83–111 for verification and token scope, 113–177 for Stripe prerequisites, mandates and PaymentIntents, 179–223 for SetupIntents, 225–247 for Sandbox testing, 249–263 for synchronous errors and 265–278 for adding a payout bank account to an Accounts v1 connected account with permission to create external accounts for it.

## Related

[[stripe]] · [[stripe-ach-direct-debit]]

## Raw Sources

- [[raw/stripe-payments-ach-direct-debit-plaid-processor-token-integration-2026-12-29|December 29, 2026 · Use Plaid processor tokens with ACH Direct Debit]]

