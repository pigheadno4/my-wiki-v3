---
title: "Stripe Issuing — Cardholder object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/cardholders/object"
raw_files:
  - "stripe-api-issuing-cardholders-object-2026-11-07.md"
tags: [stripe, issuing, cardholders, cards, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API reference defines `issuing.cardholder`. Its billing and printed name identify the Cardholder. The object has nullable company or individual details, verification [`requirements`](https://docs.stripe.com/api/issuing/cardholders/object.md?query=requirements) and spending controls that apply across the holder's cards. See the linked field queries for nested structures (raw lines 51–81 and 95–99).

- [[source-stripe-issuing-controls-spending-controls]] — November 2026 Stripe guide — Issuing spending controls.

## Status, verification and decline reasons

| Status | Authorization behavior |
| --- | --- |
| `active` | The platform enables attached-card authorizations, but pending identity verification may still block them. |
| `blocked` | Irreversible. Attached-card authorizations decline with `cardholder_blocked`. |
| `inactive` | Attached-card authorizations decline with `cardholder_inactive`. |

The non-live example shows an individual with `status=active`, `requirements.past_due` and null `individual` details. The example does not establish a universal set of verification fields or successful authorization (raw lines 9–49 and 101–111).

- [[source-stripe-issuing-connect-cardholders-controls]] — November 2026 Stripe guide — Cardholder controls.

- [[source-stripe-issuing-issuing-watchlist]] — November 2026 Stripe guide — Issuing watchlist.

## Contact, locale and cardholder type

The nullable `phone_number` is required for cardholders who will create EU cards. Ordered `preferred_locales` affect 3D Secure and one-time-password messages. The listed values are `de`, `en`, `es`, `fr` and `it`. Company type depends on use-case availability. See [Choose a cardholder type](https://docs.stripe.com/issuing/other/choose-cardholder.md) for program and type guidance. For Celtic Spend Cards, individual Cardholders must accept Authorized User Terms before activating their card (raw lines 83–93 and 113–120).

- [[source-stripe-issuing-3d-secure]] — November 2026 Stripe guide — Cardholder authentication using 3D Secure.

## Related

- [[source-stripe-api-issuing-cardholders-create]] — Cardholder creation and program scope.
- [[source-stripe-api-issuing-cards-object]] — the separate Card object and its card-level status.
- [[stripe-issuing#Cardholders and cards]] — Issuing card and cardholder context.

## Raw Sources

- [[raw/stripe-api-issuing-cardholders-object-2026-11-07|Issuing Cardholder object, captured 2026-11-07]]
