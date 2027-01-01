---
title: "PayPal · Klarna · Renew an authorization before expiry"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/manage-klarna-payments/reauthorize-order"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/klarna/manage-klarna-payments/reauthorize-order-2027-01-01.md"
tags: [paypal, apm, klarna, authorization, reauthorization]
---

## Overview

The limited-release guide describes how to renew an authorization when fulfillment is delayed. Call `POST /v2/payments/authorizations/{authorization_id}/reauthorize` with an access token before expiry (line 16).

## Key takeaways

- A successful renewal starts a new 28-day default period on the date of the request. Use the new ID and updated expiry for future operations (lines 20 and 64–68).
- The guide allows an amount increase and describes a custom `payment_source.klarna.authorization_context.expiration_time` (lines 16–18). It gives no numerical ceiling for the increase.

## Details

The example submits an `amount` of GBP 10.99. The response shows a `CREATED` authorization with fresh `self`, `capture`, `void` and `reauthorize` links. Although the text lists an updated expiry, the example body omits its timestamp (lines 22–68).

> [!warning] Contradiction · Renewal timing, January 1, 2027
> The [[source-paypal-portal-klarna-authorize-payment|authorize response table]] suggests using the link if authorization expires before capture (line 179). The renewal procedure says to renew before expiry (line 16). Schedule renewal before the deadline. These pages do not establish that an expired authorization can be restored.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-klarna]], [[paypal-apm]]
- [[source-paypal-portal-klarna-capture-payment|Capturing an authorization]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/klarna/manage-klarna-payments/reauthorize-order-2027-01-01|Klarna · Renew an authorization before expiry · January 1, 2027]] — PayPal Developer, limited release
