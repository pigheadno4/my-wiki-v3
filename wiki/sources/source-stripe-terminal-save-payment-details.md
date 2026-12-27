---
title: "Stripe Terminal: Collect and Save Payment Details for Future Use"
type: source
date_ingested: 2026-05-01
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/saving-payment-details/overview"
raw_files:
  - "stripe-terminal-features-saving-payment-details-overview-2026-11-07.md"
  - "stripe-terminal-save-payment-details-2025.md"
tags: [stripe, stripe-terminal, saved-payment-methods, generated-card, off-session, card-fingerprint, compliance, recurring-payments]
date_updated: 2026-12-22
---

## November 2026 · terminal/features/saving-payment-details/overview

The November 7, 2026 Terminal overview described collecting payment methods in person, including NFC-based mobile wallets, for online reuse. It covered starting a Billing subscription, saving details to a customer’s online account and deferring payment. It linked separate guides for saving without charging and saving after payment (L7–16).

> [!warning] Contradiction
> The earlier source summary describes `generated_card` creation unconditionally. The November overview says Stripe can create one in most cases. A card-present PaymentMethod used with a PaymentIntent or SetupIntent cannot itself be saved directly (L20).

- To reuse a card or mobile wallet saved from a Terminal PaymentIntent, attach the `generated_card` to a customer-configured `Account` or `Customer`. Attachment to a PaymentIntent alone prevents future reuse (L26–28).
- For a later charge, create and confirm a PaymentIntent with the saved method. Outside checkout, set `off_session=true`. The PaymentIntent returns an error if customer authentication is required. Generated-card payments are online payments and cannot use Terminal SDK methods, including `confirmPaymentIntent` (L24–32, L60).
- The curl examples use `customer_account` for Accounts v2 and `customer` for Customers v1. Both illustrate creation with an amount of 1099 JPY. Neither shows `off_session` or confirmation (L34–58).
- The `fingerprint` on `card_present` and `card` PaymentMethods identifies a card number and can help correlate retail and online transactions. Mobile wallet cards such as Apple Pay or Google Pay do not share the fingerprint of the card used online. Starting with API version `2018-01-23`, the overview described a uniform fingerprint across a Connect platform’s connected accounts for these PaymentMethods, allowing the platform to look up the card’s charges in a connected account (L64–66).
- Merchants remain responsible for applicable laws, regulations and network rules. The overview mentioned MOTO orders in this compliance context. Checkout terms must explain how details will be saved and allow customers to opt in (L70–72).
- For off-session charges, terms must also cover authority to initiate specified payments, expected timing and frequency, how amounts are determined and any subscription cancellation policy. Keep a record of the customer’s written agreement and limit use to the stated purpose. Combining off-session charging with future checkout display requires explicit consent. A checkbox was one example (L72–81).

- [[stripe]]

## Summary

Overview of how Stripe Terminal can collect and save payment methods for future online reuse. Covers the `generated_card` mechanism, off-session charging, card fingerprints for customer recognition, and compliance requirements.

## Key Takeaways

- **Can't save card-present directly**: PaymentIntent or SetupIntent with card-present can't save the PaymentMethod directly — Stripe instead creates a `generated_card` PaymentMethod representing the same card
- **Must attach to Customer/Account**: `generated_card` must be attached to a `Customer` (v1) or customer-configured `Account` (v2) to be reusable; attaching only to a PaymentIntent without a Customer/Account makes it non-reusable
- **Two save flows**: save directly (without charging) or save after payment — see sub-pages
- **Off-session charging**: set `off_session: true` when charging outside checkout flow; Terminal SDK methods can't process `generated_card` payments (they're online payments)
- **Card fingerprints**: `card_present` PaymentMethods have the same `fingerprint` attribute as `card` — use to correlate in-person and online transactions by the same card. Mobile wallet fingerprints differ from the underlying card's online fingerprint
- **Connect**: The May 2026 Terminal capture describes consistent fingerprints across a platform’s connected accounts for `card_present` and `card` PaymentMethods starting with API version `2018-01-23` (raw line 77). The date-linked changelog describes the separate legacy Card and Bank Account object scope.

- [[source-stripe-api-cards-object#January 2018 Connect fingerprint scope]] — January 2018 archived Connect platform view of legacy Card and Bank Account fingerprints.

- [[source-stripe-api-charges-object#February 2026 Clover Terminal reader and location details]] — 2026-02-25.clover reference. Dated Terminal Charge reader and location fields and method scope.

## Compliance Requirements

When saving payment details, merchants must:

1. Add checkout terms stating how payment method details will be saved and allow opt-in
2. If charging off-session, terms must cover:
   - Customer's agreement to payment initiation on their behalf
   - Timing and frequency of payments (installment, subscription, or unscheduled)
   - How the payment amount is determined
   - Cancellation policy (for subscriptions)
3. Keep a written record of customer agreement
4. Only use saved payment method for the specific purpose stated in terms
5. If combining off-session charging AND saving for future checkout presentation, must explicitly collect consent (e.g., "Save my payment method for future use" checkbox)

## See Also

- [[stripe-terminal-save-payment-details]] — concept page
- [[stripe-terminal]] — full Stripe Terminal concept page
- [[stripe-saved-payment-methods]] — online saved payment methods (non-Terminal)

## Raw Sources

- [[raw/stripe-terminal-features-saving-payment-details-overview-2026-11-07|terminal/features/saving-payment-details/overview · 2026-11-07]]

- [[stripe-terminal-save-payment-details-2025]] — verbatim webpage content
