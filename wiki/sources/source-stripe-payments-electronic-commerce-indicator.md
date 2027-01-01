---
title: "Stripe — Electronic Commerce Indicator on Card Payments"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/electronic-commerce-indicator"
raw_files:
  - "stripe-payments-electronic-commerce-indicator-2026-11-07.md"
tags: [stripe, 3d-secure]
---

## Overview

The November 7, 2026 guide explains how to read the final Electronic Commerce Indicator (ECI) returned in the authorization response for Visa and Mastercard card payments, including Apple Pay, Google Pay and 3D Secure transactions. It covers authentication levels and conditional fraud-dispute liability shift.

## Key takeaways and detail locators

- On the Charge, use `payment_method_details.card.electronic_commerce_indicator` when both ECI fields are present. The nested `three_d_secure.electronic_commerce_indicator` is the provisional value sent in the authorization request. In the Visa example, successful 3DS authentication produced `05`, but the network returned `07`, ruling out liability shift. (L118–125)
- Interpret ECI strings by network. Visa uses `05` for full authentication, `06` for an attempt and `07` for no authentication. Mastercard uses `02` for full authentication, `01` for an attempt, `00` for failed or unavailable authentication, `04` for Identity Check Data Only, `06` for merchant liability and `07` for partial shipment or recurring payment. The lists are incomplete. Visa uses `02` for a recurring transaction. (L25–44)
- An unauthenticated response ECI rules out liability shift, including Visa `07` and Mastercard `00`, `04` or `06`. An authenticated value alone cannot establish a shift. Network rules and transaction conditions such as cryptogram validity and merchant category eligibility also matter. (L46, L172)
- A missing response ECI appears as `null` in the API. Visa and Mastercard can omit it, in which case the Dashboard shows a dash under Payment method. Other networks do not return response ECI, and the Dashboard hides the field. (L48, L147–150, L170)
- Expand `latest_charge` when confirming a PaymentIntent, retrieve an existing Charge or inspect a webhook payload that includes the Charge. In Sigma, query `payment_method_details.card_electronic_commerce_indicator`. (L52–56, L87–110, L154)
- When you counter a fraud dispute and the response ECI indicates authentication, Stripe automatically includes it in the evidence. The guide recommends supplying additional details. (L162)
- API coverage starts June 10, 2026, with no backfill for earlier non-preview data. Sigma and Data Pipeline coverage starts July 22, 2026, with no earlier backfill. (L171)

## Related

- [[stripe]]
- [[stripe-3d-secure]]

## Raw Sources

- [[raw/stripe-payments-electronic-commerce-indicator-2026-11-07|payments/electronic-commerce-indicator · 2026-11-07]]
