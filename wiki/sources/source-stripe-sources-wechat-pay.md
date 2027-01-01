---
title: "Stripe — WeChat Pay payments with Sources (deprecated)"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/sources/wechat-pay"
raw_files:
  - "stripe-sources-wechat-pay-2026-11-07.md"
tags: [stripe, sources]
---

## Overview

The November 7, 2026 capture documented the deprecated WeChat Pay Sources integration for payments from customers in China. Customers authorized a single-use Source by scanning a QR code in WeChat, after which the integration had to create a Charge. Stripe required existing integrations to migrate to the Payment Methods API and described removal of local payment method support as planned. The guide pointed to the Payment Intents and Payment Methods migration guide and the superseding WeChat Pay documentation (L5–24).

## Key takeaways and detail locators

- The integration could create a `wechat` Source client-side with Stripe.js and a publishable key or server-side through the Source creation endpoint. The amount had to be a positive integer in the smallest currency unit. The currency had to be the default for the Stripe user’s country and one of `aud`, `cad`, `eur`, `gbp`, `hkd`, `jpy`, `sgd` or `usd` (L26–49).
- The account statement descriptor applied by default. A custom `statement_descriptor` of up to 32 characters had to be supplied at Source creation before authorization. Setting it on the subsequent Charge had no effect (L81–99).
- For Source creation errors, the guide advised offering another payment method for `payment_method_not_available` and retrying creation for `processing_error` (L101–108).
- A `pending` Source could not be charged. The integration displayed a QR code generated from `wechat[qr_code_url]`. Authorization made the Source `chargeable` asynchronously, while refusal produced `failed`. In testing, any QR scanner could open a Stripe page to authorize or cancel the payment (L110–126).
- The integration had to use webhooks to detect Source status changes. The `source.chargeable` handler could submit the Source ID as `source` to `/v1/charges`. The Source could not fund recurring or additional payments. After authorization, the guide described synchronous Charge success unless an unexpected error occurred and recommended waiting for `charge.succeeded` before confirming the order to the customer (L128–164).
- Under the legacy guide, WeChat Pay and Stripe handled illicit account use internally. Only complaints about goods or services gave rise to disputes. Stripe sent `charge.dispute.created` and deducted the disputed amount from the Stripe balance. Refund requests were limited to 180 days from the original charge (L166–172).
- Unused `pending` Sources expired after one hour. The guide required charging a `chargeable` Source within six hours of that transition or before the settlement cutoff of 23:45 China Standard Time (GMT+8). Missing the deadline triggered `canceled` and `source.canceled`. Stripe automatically refunded the authorized payment without transferring funds to the merchant’s account. The guide instructed the merchant to cancel the order and notify the customer (L174–178).

## Related

- [[stripe]]
- [[stripe-sources]]

## Raw Sources

- [[raw/stripe-sources-wechat-pay-2026-11-07|sources/wechat-pay · 2026-11-07]]
