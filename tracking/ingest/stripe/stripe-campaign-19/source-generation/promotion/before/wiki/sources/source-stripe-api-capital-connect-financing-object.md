---
title: "Stripe API: Capital Financing Offer Object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/capital/connect_financing_object"
raw_files:
  - "stripe-api-capital-connect-financing-object-2026-11-07.md"
tags: [stripe, capital, connect, financing, offers]
---

## Overview

The November 7, 2026 [[stripe]] API reference describes `capital.financing_offer` for a merchant account. It distinguishes offered and accepted terms and records financing type, product type, expiration timestamp, replacement relationships and status transitions. The JSON example shows an undelivered standard flex-loan offer with `livemode: true` (raw lines 9–46, 75–115 and 150–158).

## Offer delivery and status

- Every offer starts `undelivered`. Deliver it to its Connected account using approved marketing materials, then mark it delivered via the referenced `mark_delivered` endpoint. The object specifies `disclaimer_variant` for user-facing surfaces. Stripe's linked marketing guidance supplies the wording (raw lines 51–73, 129–130 and 147–151).
- `accepted` reflects Connected account acceptance. The `canceled` description says the Connected account contacted Capital’s servicing team within 48 hours of acceptance to request cancellation. `rejected` is Capital servicing’s decision on the application, with a reason emailed to the Connected account (raw lines 117–124 and 141–142).
- `expires_after` gives the expiration timestamp. The status description says offers usually expire 30 days after creation. `paid_out` records payout to the Connected account. Use `fully_repaid` for full repayment because the reference says the legacy `completed` status is no longer used (raw lines 75–76 and 126–139).

## Detail locators

- Financing types, test/live field, standard and refill product types, and replacement fields are on raw lines 81–115. Disclaimer variants and lender/market descriptions are on lines 51–73.
- See [[stripe-payouts#Supported Bank Account Types|Stripe Payouts]] for the separate financing proceeds destination route.

## Raw Sources

- [[raw/stripe-api-capital-connect-financing-object-2026-11-07|Capital Financing Offer object, 2026-11-07]]

## Related raw API references

- [[raw/stripe-api-capital-financing-offers-mark-delivered-2026-11-07|Mark a financing offer delivered]]
- [[raw/stripe-capital-marketing-2026-11-07|Stripe Capital marketing guidance]]
- [[raw/stripe-capital-how-capital-for-platforms-works-2026-11-07|How Capital for platforms works]]
- [[raw/stripe-capital-refills-2026-11-07|Capital refills]]
