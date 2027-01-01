---
title: "Stripe — Data Only 3D Secure"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/3d-secure/data-only"
raw_files:
  - "stripe-payments-3d-secure-data-only-2026-11-07.md"
tags: [stripe, 3d-secure]
---

## Overview

The November 7, 2026 guide describes Data Only, also called Data Share Only (DSO), for Authorization Boost merchants. Stripe automatically selects eligible transactions and shares transaction and cardholder data through 3DS to inform the issuer’s subsequent authorization decision. A challenge is impossible, and liability generally doesn’t shift to the issuer. The guide covers Visa DCAP qualification, conditional IC+ cost benefits and how to identify Data Only in the Dashboard and Charge API.

## Key takeaways and detail locators

- **Availability** — Only Authorization Boost merchants are eligible. Stripe directs merchants to their Stripe representative about enabling Data Only for their account.
- **Understand Data Only** — Stripe sends an authentication request through the 3DS protocol when its model predicts that Data Only is likely to improve authorization outcomes on an eligible transaction. The issuer uses the data as context for the subsequent authorization request. The flow requires no integration action or cardholder authentication. Liability generally doesn’t shift to the issuer.
- **Digital Commerce Authentication Program (DCAP)** — Visa’s card-not-present program requires all applicable regional fields. The guide lists cardholder IP address, billing address, email address, device ID except in Europe and phone number except in the US. Stripe automatically captures the device ID and IP address. Providing the other required fields on more transactions increases DCAP coverage.
- **Digital Commerce Authentication Program (DCAP)** — For eligible Authorization Boost transactions, Stripe submits available data through Data Only when its models predict lower net costs while maintaining or improving authorization performance. IC+ merchants can receive interchange benefits in certain regions. US and Canadian programs offer additional benefits when qualifying transactions combine DCAP with network tokens.
- **View Data Only in the Dashboard** — The payment timeline on the transaction details page displays “Data Only 3D Secure authentication was performed.”
- **View Data Only in the API** — Starting with API version `2026-09-30.endive`, the Charge field `payment_method_details.card.three_d_secure.result` reports `data_share_only` only for Data Only transactions after September 30, 2026. Previously, `three_d_secure` was `null` for both Data Only transactions and charges without 3DS. Charge events including `charge.succeeded` and `charge.captured` also include `three_d_secure` for Data Only transactions.

## Related

- [[stripe]]
- [[stripe-3d-secure]]

## Raw Sources

- [[raw/stripe-payments-3d-secure-data-only-2026-11-07|payments/3d-secure/data-only · 2026-11-07]]
