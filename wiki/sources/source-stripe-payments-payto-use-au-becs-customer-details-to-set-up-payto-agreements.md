---
title: "Stripe — Use existing AU BECS customer details to set up PayTo agreements"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/payto/use-au-becs-customer-details-to-set-up-payto-agreements"
raw_files:
  - "stripe-payments-payto-use-au-becs-customer-details-to-set-up-payto-agreements-2026-11-07.md"
tags: [stripe, real-time-payments]
---

## Overview

The November 7, 2026 guide described how to reuse existing AU BECS customer details to request new PayTo mandates through Stripe APIs. Each customer still had to authorize the new mandate, even when requests were sent in bulk.

## Key takeaways and detail locators

- Before initiating setup, merchants had to inform customers of the new mandate, provide terms matching the SetupIntent’s `mandate_options` and include customer support contact details. The guide allowed bulk requests for multiple customers. (L9–19)
- For each customer and bank account, the merchant created or retrieved a Customer and associated it with the mandate. Creating and confirming a SetupIntent initiated authorization. (L21–30)
- The REST examples used `payment_method_data[payto][account_bsb]` and `payment_method_data[payto][account_number]`, or alternatively `payment_method_data[payto][pay_id]`. The PayID example supplied no explicit billing email. Both illustrated `confirm=true`, a mandate amount of `1000` and online acceptance data including an IP address and user agent. These examples did not establish field requirements or successful execution. (L32–63)
- The bank typically sent a push notification or email requesting approval. Customer approval completed setup. Both acceptance and rejection triggered `mandate.updated`, so the event alone did not establish approval. (L65)
- The guide directed merchants to store the new PaymentMethod ID for future payments, retrieving it from the SetupIntent confirmation response or by listing the customer’s PaymentMethods. (L67–69)

## Related

- [[stripe]]
- [[stripe-real-time-payments]]

## Raw Sources

- [[raw/stripe-payments-payto-use-au-becs-customer-details-to-set-up-payto-agreements-2026-11-07|payments/payto/use-au-becs-customer-details-to-set-up-payto-agreements · 2026-11-07]]
