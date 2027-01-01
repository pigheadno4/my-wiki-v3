---
title: "Stripe — SetupIntent object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/setup_intents/object"
raw_files:
  - "stripe-api-setup-intents-object-2026-12-29.md"
  - "stripe-api-setup-intents-object-2026-11-07.md"
tags: [stripe, api-v1, setup-intents, payment-methods, mandates]
---

## December 29, 2026 · The SetupIntent object

Stripe’s `setup_intent` object reports payment method setup for future use. The December reference adds `vipps` to the documented exclusions and explicitly includes sandbox objects in `livemode=false`.

- Check `excluded_payment_method_types` separately from `allowed_payment_method_types` and `payment_method_types`. An enum entry alone does not establish account eligibility. Keep the `client_secret` out of storage and logs, expose it only to the customer and enable TLS on pages that include it.
- Successful setup attaches the method to the specified `customer`. For a non-wallet `card_present` method, the `generated_card` associated with `latest_attempt` attaches to the Customer instead. When `customer_account` is specified, successful setup attaches the method to that Account. Methods attached to another Customer or Account of the corresponding type cannot be used.

On 2026-11-07, `vipps` appeared in the allowed list but was absent from the exclusions, and `livemode=false` described test mode (lines 340–341, 391–392, 550–554, 576–577). On 2026-12-29, the exclusions also list `vipps`, and `livemode=false` covers all non-live objects, explicitly including sandboxes (lines 340–341, 391–392, 550–557, 579–580). The `shopeepay` description now names ShopeePay / SPayLater without changing the enum key (both captures, lines 298–299). The status link changed while the six states stayed the same (2026-11-07 lines 606–614 and 2026-12-29 lines 609–617).

Evidence — [[raw/stripe-api-setup-intents-object-2026-12-29|The SetupIntent object, December 29]] · Attributes, lines 52–53, 298–299, 340–341, 355–358, 370–386, 391–392, 550–557, 579–580, 594–595 and 603–622.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes the `setup_intent` object used to prepare a payment method for future use. Its statuses are `requires_payment_method`, `requires_confirmation`, `requires_action`, `processing`, `canceled` and `succeeded`. `usage` defaults to `off_session` when omitted and can be set to `on_session` for customer-present-only reuse (raw lines 606–619).

## Ownership and payment method setup

Successful setup attaches the method to the specified `customer` or `customer_account` when present. Methods attached to a different Customer or Account of the corresponding type cannot be used. `attach_to_self` applies to the in-context Stripe Account's own money movement, and cannot be `true` for Customer setup. `flow_directions` records intended inbound or outbound use, or both (raw lines 355–358, 378–386 and 562–568).

For `card_present` methods outside digital wallets, the `generated_card` associated with the latest attempt attaches to the Customer instead. The object leaves digital-wallet attachment behavior unspecified. `allowed_payment_method_types` governs which types Stripe considers offering, `excluded_payment_method_types` describes exclusions, and `payment_method_types` reports the types the intent is allowed to set up (raw lines 52–53, 391–392 and 591–601).

- [[raw/stripe-changelog-clover-2025-10-29-exclude-payment-methods-setup-intents-2026-11-07]] — 2025-10-29.clover reference. Dated SetupIntent payment method exclusion input and readback scope.

- [[raw/stripe-changelog-acacia-2024-09-30-adds-girocard-paymentmethod-brand-network-2026-11-07]] — Acacia archived Girocard `card.network` option on specific operations and object responses.

- [[source-stripe-wechat-pay#May 2025 Basil WeChat Pay SetupIntent support]] — 2025-05-28.basil reference. Off-session WeChat Pay SetupIntent schema additions with historical scope.

- [[source-stripe-api-mandates-object#September 2026 Endive inactive India card mandate readback]] — 2026-09-30.endive reference. Dated India card mandate visibility with inactive status.

## Client secret and diagnostics

The SetupIntent's nullable `client_secret` supports retrieval with a publishable key and can complete setup from the frontend. Keep it out of storage and logs, expose it only to the customer, and use TLS on pages that include it (raw lines 370–373).

`next_action` tells the integration how to continue setup when present. `last_setup_error` describes the previous confirmation error, and `latest_attempt` identifies the latest [[source-stripe-api-setup-attempts-object|SetupAttempt]]. `mandate` is the generated multi-use mandate and `single_use_mandate` identifies the separate generated single-use mandate (raw lines 570–586 and 603–604). The test-mode fixture shows `requires_payment_method`, `usage=off_session` and no attached payment method or mandate (raw lines 9–42).

- [[raw/stripe-changelog-2022-11-15-adds-decline-codes-setupintent-2026-11-07]] — November 2022 historical SetupIntent five-code list.

- [[source-stripe-web-elements-overview#September 2025 Clover Stripe.js Intent state validation]] — 2025-09-30.clover Stripe.js release. Dated browser client-secret validation before rendering Elements.

## Related Pages

- [[stripe-setup-intents]] — SetupIntent lifecycle, ownership and diagnostics.
- [[source-stripe-payment-intents#Saving a payment method]] — General setup for future use.
- [[source-stripe-checkout-save-and-reuse]] — Checkout setup mode and reuse.
- [[source-stripe-save-and-reuse-elements#Setup Intents Path]] — Payment Element SetupIntent verification, saving and retrieval.
- [[source-stripe-subscriptions-setup-intents]] — SetupIntents in zero-payment subscriptions.
- [[source-stripe-nz-becs-migrate-from-processor]] — NZ BECS migration and stored methods.

## Raw Sources

- [[raw/stripe-api-setup-intents-object-2026-12-29|December 29, 2026 · The SetupIntent object]]

- [[raw/stripe-api-setup-intents-object-2026-11-07|SetupIntent object API, captured 2026-11-07]]
