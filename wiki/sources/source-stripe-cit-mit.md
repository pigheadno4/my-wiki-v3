---
title: "Stripe: CIT and MIT"
type: source
date_ingested: 2026-05-01
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/cits-and-mits"
raw_files:
  - "stripe-payments-cits-and-mits-2026-11-07.md"
  - "stripe-cit-mit-2025.md"
tags: [stripe, cards, cit, mit, merchant-initiated, subscriptions, compliance, card-account-updater]
date_updated: 2026-12-21
---

## November 2026 · payments/cits-and-mits

The November 7, 2026 guide at `/payments/cits-and-mits` explains how card networks classify payments by customer participation and what merchants must do when saving and reusing payment credentials. The earlier guide at `/payments/cit-mit` remains available as historical evidence.

- A merchant initiates an MIT without the customer’s direct participation under a prior agreement authorizing storage and use of their credentials. CITs normally cover other transactions, including those where the cardholder is available to participate. (L9, L15, L44)
- For any purpose, merchants must comply with applicable laws, regulations and network rules, explain storage in their website or app terms and obtain customer opt-in before saving payment information. Use is limited to the purposes stated in those terms. Automatic subscription renewals require explicit consent. (L19–21)
- For offline charges, the terms must cover authorization for specified transactions, expected timing and frequency, how amounts are determined and any subscription cancellation policy. Keep a record of each customer’s agreement. (L23–30)

> [!warning] Contradiction
> The earlier summary requires a written agreement. The November guide requires prior agreement and a record of each customer’s acceptance but specifies no particular agreement format. (L15, L30)

- Card Account Updater can change a saved card’s brand. On `payment_method.automatically_updated`, compare `brand` in `previous_attributes` with `brand` on the associated `card` object. If the brand changes, prompt the cardholder to update the payment method and suspend all MITs on that card until the cardholder gives a new agreement. (L34–40)
- The guide cites Visa as an example of authorization validity varying by transaction type. For API users, it identifies `payment_method_details.card.capture_before` on the charge as the most reliable way to determine that charge’s authorization window. (L11)

See [[stripe-saved-payment-methods]].

- [[stripe]]

## Summary

Explains the CIT/MIT distinction imposed by card networks, MIT compliance requirements, and the card brand change rule that blocks MIT until new cardholder agreement is obtained.

## Key Details

**MIT**: merchant-initiated without customer present; requires prior written agreement covering transaction types, frequency, amount, cancellation policy.

**Card brand change**: Card Account Updater may change card brand → must prompt cardholder to update; cannot charge MIT until new agreement. Detect via `payment_method.automatically_updated` event.

**Authorization window**: differs by CIT vs MIT; use `payment_method_details.card.capture_before` for accurate window.

## Raw Sources

- [[raw/stripe-payments-cits-and-mits-2026-11-07|payments/cits-and-mits · 2026-11-07]]

- [[stripe-cit-mit-2025]] — verbatim webpage content
