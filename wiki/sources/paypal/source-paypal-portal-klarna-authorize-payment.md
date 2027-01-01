---
title: "PayPal · Klarna · Authorize an approved order"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/authorize-payment"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/authorize-payment-2027-01-01.md"
tags: [paypal, apm, klarna, orders-api, authorization]
---

## Overview

This limited-release procedure applies to manual Klarna authorization. It prepares the approved payment for capture (lines 18–25).

## Key takeaways

- Check `CHECKOUT.ORDER.APPROVED` or poll `GET /v2/checkout/orders/{order_id}` for the change from `PAYER_ACTION_REQUIRED` to `APPROVED` (lines 20–23).
- Send `POST /v2/checkout/orders/{order_id}/authorize` with a bearer access token. The example includes `PayPal-Request-Id` (lines 25–33).

## Details

Under `payment_source.klarna` the table marks `country_code`, `name` with `given_name`, `email` and `experience_context.locale` as required. It describes an optional UTC expiration under `authorization_context`. Check the locale representation before implementing. The table labels it an object but the example supplies a string (lines 34–65 and 158–168).

The authorization sample uses `email` and `UK` (lines 40–52). The [[source-paypal-portal-klarna-create-order-manual-authorization|manual create-order sample]] uses `email_address` and `GB` (lines 113–125), and the [[source-paypal-portal-klarna-supported-countries-payment-options|country table]] lists `GB` (line 75). Check the fields for each operation before reusing payloads.

In the example, the top-level `id` identifies the order and its status is `COMPLETED`. Under `purchase_units[].payments.authorizations[]` a different `id` identifies a `CREATED` authorization, with links for capture, void and reauthorization. Save that authorization ID separately. The response does not show a completed capture (lines 69–152 and 174–179).

> [!warning] Contradiction · Renewal timing, January 1, 2027
> The authorize response table suggests using the link if authorization expires before capture (line 179). The [[source-paypal-portal-klarna-reauthorize-order|renewal procedure]] says to renew before expiry (line 16). Schedule renewal before the deadline. These pages do not establish that an expired authorization can be restored.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-klarna]], [[paypal-apm]]
- [[source-paypal-portal-klarna-create-order-manual-authorization|Manual order creation]] and [[source-paypal-portal-klarna-redirect-buyer|buyer approval]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/authorize-payment-2027-01-01|Klarna · Authorize an approved order · January 1, 2027]] — PayPal Developer, limited release
