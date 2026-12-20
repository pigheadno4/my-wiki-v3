---
title: "Stripe Issuing — Update a cardholder"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/cardholders/update"
raw_files:
  - "stripe-api-issuing-cardholders-update-2026-11-07.md"
tags: [stripe, issuing, cardholders, cards, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/issuing/cardholders/{id}`. It updates the supplied fields and leaves omitted parameters unchanged. Supply a valid Cardholder ID to receive the updated Cardholder. The capture does not specify how updates to nested objects merge (raw lines 5–7, 16–23, 71–88 and 117–119).

## Authorization and contact changes

- Update accepts `active` and `inactive`. The platform can enable an active Cardholder, but incomplete Stripe identity review can still block attached-card authorizations. An inactive Cardholder causes attached cards to decline with `cardholder_inactive`. For the separately documented irreversible state, see [[source-stripe-api-issuing-cardholders-object#Status, verification and decline reasons]] (raw lines 108–115).
- The phone field is optional in the update table and required for Cardholders who will create EU cards. Ordered `preferred_locales` affect 3D Secure and one-time-password messages. Spending controls apply across that Cardholder's cards (raw lines 93–106).
- To clear metadata, post an empty value for the individual key or for the entire map. The `2026-10-28.endive` example changes one metadata value and returns a non-live active Cardholder with past-due requirements. It does not demonstrate a status or verification change (raw lines 9–23, 44–67 and 90–91).

## Related

- [[stripe-issuing#Cardholders and cards]] — resource and status context.
- [[source-stripe-api-issuing-authorizations-object]] — authorization outcomes.
- [[source-stripe-radar-issuing]] — separate issuer-side risk evaluation.

## Raw Sources

- [[raw/stripe-api-issuing-cardholders-update-2026-11-07|Update an Issuing Cardholder, captured 2026-11-07]]
