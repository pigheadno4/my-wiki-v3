---
title: "Stripe Gift Card Payments"
type: concept
category: technology
tags: [stripe, gift-cards, stored-value, private-preview]
---

## Overview

The November 7, 2026 [Stripe guide](https://docs.stripe.com/payments/gift-cards) describes a private preview for closed-loop gift cards. Customers redeem stored value with one business or a related group. Settlement happens outside Stripe. See [[source-stripe-payments-gift-cards]] for eligibility, provider onboarding and the payment flow.

## Sources

- [[source-stripe-payments-gift-cards]] — Private-preview guide to US closed-loop gift card redemption, Connect settlement, SVS constraints and decline handling.

> [!warning] Contradiction
> The generic example shows a failed balance check with `invalid_account` and `card_not_activated`, while the SVS section says inactive-card balance checks succeed with zero balance. The example does not identify its provider or reconcile the codes. See [[source-stripe-payments-gift-cards]].

- [[source-stripe-payments-gift-cards-decline-codes]] — Private preview reference for gift card charge and operation declines, retry guidance, customer disclosures and reader-dependent PIN handling.
- [[source-stripe-payments-gift-cards-operations]] — Private-preview GiftCard API guide covering non-payment operations, reload recovery, void restrictions and Connect credentials.

## Related

- [[stripe-terminal-gift-cards]] — Reader actions for in-person gift card operations.
- [[stripe-payment-methods]]
- [[stripe]]
