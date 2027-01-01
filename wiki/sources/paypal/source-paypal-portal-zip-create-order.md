---
title: "PayPal · Zip · Create an automatically captured Zip order"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/zip/accept-zip-payments/create-order"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/zip/accept-zip-payments/create-order-2027-01-01.md"
tags: [paypal, apm, zip, orders-api, checkout]
---

## Overview

The limited-release Zip integration uses `POST /v2/checkout/orders` with an access token, `intent` set to `CAPTURE` and `processing_instruction` set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. Include the Zip source on creation (lines 16–35).

## Key takeaways

- Under `payment_source.zip` require `name.given_name` and `name.surname`, `country_code` (US or AU), `phone` and `experience_context.return_url` and `experience_context.cancel_url` (lines 258–275).
- Use `phone.country_code` of `1` for US or `61` for AU with the national number alone in `phone.national_number`. If present, `billing_address` needs `address_line_1`, `admin_area_1`, `admin_area_2`, `postal_code` and `country_code` (lines 264–272).
- Include `amount.value`, `amount.currency_code` (USD or AUD) and `invoice_id` for each purchase unit. Shipping and items are recommended. `reference_id` defaults to `default` (lines 276–286).

## Details

### Order result

Store the order `id`. At `PAYER_ACTION_REQUIRED` redirect the buyer to the `payer-action` URL PayPal supplies. The example uses a QA host. After approval PayPal captures the payment and the order becomes `COMPLETED`. No additional capture call is needed. Monitor the payment before providing confirmation and a receipt or tracking details (lines 132–244 and 294–302).

### Scope of the parameter table

The page refers to Partner Referrals at lines 248 and 306–307. Those references concern onboarding. The request, example and parameter rows above describe Orders v2.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-zip]], [[paypal-apm]]
- [[source-paypal-portal-zip-supported-countries-payment-options|Zip product limits]] and [[source-paypal-portal-zip-set-up|Partner enrollment]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/zip/accept-zip-payments/create-order-2027-01-01|Zip · Create an automatically captured Zip order · January 1, 2027]] — PayPal Developer, limited release
