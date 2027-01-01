---
title: "Stripe — Gift card decline codes"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/gift-cards/decline-codes"
raw_files:
  - "stripe-payments-gift-cards-decline-codes-2026-12-29.md"
  - "stripe-payments-gift-cards-decline-codes-2026-11-07.md"
tags: [stripe, gift-cards]
---

## December 29, 2026 · Gift card decline codes

Stripe’s December 29, 2026 private preview guide requires an existing relationship with a supported third-party gift card provider to use the integration. It explains how to respond when a gift card charge or operation fails.

- Discuss preview eligibility with your Account Executive or email terminal-gift-cards@stripe.com. Include the acceptance use case, Terminal device and integration type, provider, countries and estimated annual gift card transaction volume (L9–15).
- Retries won’t succeed for `card_already_activated`, `currency_not_supported`, `invalid_amount` or `partner_action_not_supported`. Present `fraudulent`, `lost_card`, `lost_or_stolen_card` and `stolen_card` to customers as `partner_generic_decline` without disclosing the reason (L23–24, L27, L31, L34–35, L37, L41).
- For `online_or_offline_pin_required`, prompt for a PIN without creating a new transaction if the reader supports Online PIN. Otherwise, the customer needs to insert the card and enter a PIN (L36).

On November 7, 2026, Stripe invited readers to request private preview access and list their provider (L9–15). On December 29, 2026, Stripe explicitly required an existing relationship with a supported third-party provider to use the integration and directed readers to discuss eligibility (L9–15). The decline codes and responses were unchanged across both captures (L19–42).

Evidence — [[raw/stripe-payments-gift-cards-decline-codes-2026-12-29|Gift card decline codes, December 29]] · December 29, 2026 L9–15 for eligibility and contact details, L17 for scope and Decline codes L19–42 for individual responses.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 private preview guide identifies the subset of Stripe decline codes used when gift card charges or operations fail and explains how to respond to specific declines.

## Key takeaways and detail locators

- Request preview access through an Account Executive or terminal-gift-cards@stripe.com. The guide lists the acceptance use case, Terminal device and integration type, provider, countries and estimated annual transaction volume to supply (L9–15).
- Retries won’t succeed for `card_already_activated`, `currency_not_supported`, `invalid_amount` or `partner_action_not_supported`. For `expired_card`, a retry might succeed after the customer resolves the account issue. For `try_again_later`, the customer can retry later (L23–24, L26, L31, L37, L42).
- Present `fraudulent`, `lost_card`, `lost_or_stolen_card` and `stolen_card` to the customer as `partner_generic_decline` without revealing the specific reason (L27, L34–35, L41).
- For `online_or_offline_pin_required`, prompt for a PIN without creating a new transaction if the reader supports Online PIN. Otherwise, the customer needs to insert the card and enter a PIN. For `invalid_pin`, the customer should retry with the correct PIN. For `pin_try_exceeded`, they must use another card or payment method (L32, L36, L39).
- Direct the customer to their issuer for `do_not_honor`, `invalid_account` or `invalid_track_data`. Ask them to correct the card number for `incorrect_number` or use another payment method for `insufficient_funds` (L25, L28–30, L33).
- The guide describes `partner_generic_decline` and `processing_error` without specifying a remedy or retry instruction for either code (L38, L40).

## Related

- [[stripe]]
- [[stripe-gift-cards]]

## Raw Sources

- [[raw/stripe-payments-gift-cards-decline-codes-2026-12-29|December 29, 2026 · Gift card decline codes]]

- [[raw/stripe-payments-gift-cards-decline-codes-2026-11-07|payments/gift-cards/decline-codes · 2026-11-07]]
