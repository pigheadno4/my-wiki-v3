---
title: "November 2026 Connect top-ups with bank account PaymentMethods"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/top-ups-with-payment-method"
raw_files:
  - "stripe-connect-top-ups-with-payment-method-2026-11-07.md"
tags: [stripe, connect, top-ups, payment-methods]
---

## November 2026 Connect top-ups with bank account PaymentMethods

The [[stripe|Stripe]] guide opens with a platform funding a merchant balance using a user’s external bank account. Its Top-ups section describes the pull as a debit from an external US bank account the funding party owns. A PaymentMethod can be reused after successful setup. Enable US bank account payments in Dashboard. Create a SetupIntent with `flow_directions` including `inbound` and `attach_to_self=true` to attach the PaymentMethod to the in-context Stripe account. Use an existing `payment_method` or inline `payment_method_data`; the examples use microdeposits for new details or pass a default bank account ID. [Setup and examples](../../raw/stripe-connect-top-ups-with-payment-method-2026-11-07.md#L7-L58) · [Default bank account](../../raw/stripe-connect-top-ups-with-payment-method-2026-11-07.md#L61-L75)

Obtain user permission to debit an external US bank account and record an offline mandate. The opt-in terms cover authorization, anticipated payment frequency and how amounts are determined. For `succeeded` the account is verified or verification is unnecessary. For `requires_action` follow `next_action`. After successful confirmation, send an email with the mandate and collected bank account details. Stripe sends it by default, with custom notification as an alternative. [Consent scope](../../raw/stripe-connect-top-ups-with-payment-method-2026-11-07.md#L23-L41) · [Verification states and email](../../raw/stripe-connect-top-ups-with-payment-method-2026-11-07.md#L77-L84)

Create a Top-up with the saved PaymentMethod. The v1 example passes `amount`, `currency` and `payment_method`, with optional description and statement descriptor. The guide gives `top-up` as the descriptor default. The guide says valid PaymentMethods produce a `succeeded` top-up in its sandbox flow and that unsupported-type or non-inbound PaymentMethods give the same validation errors in live mode. The separate test bank fixtures cover success, closed or missing accounts, insufficient funds, unauthorized or revoked debit authorization and invalid currency. Use those fixture values only with test secret keys. The capture gives no live funding or settlement outcome. [Create and test](../../raw/stripe-connect-top-ups-with-payment-method-2026-11-07.md#L86-L120)

## Related Pages

- [[stripe-topups#Top-up operations]]
- [[source-stripe-api-topups-create#Related Pages]]
- [[source-stripe-connect-top-ups#November 2026 Connect balance top-ups]]

## Raw Sources

- [[raw/stripe-connect-top-ups-with-payment-method-2026-11-07|Connect US bank account PaymentMethod top-ups, captured 2026-11-07]]
