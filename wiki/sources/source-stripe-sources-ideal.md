---
title: "Stripe — iDEAL payments with Sources"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/sources/ideal"
raw_files:
  - "stripe-sources-ideal-2026-11-07.md"
tags: [stripe, sources]
---

## Overview

The November 7, 2026 guide documented the legacy Sources-to-Charges flow for Stripe users in Europe and the United States accepting iDEAL payments from customers in the Netherlands. Stripe had deprecated Sources and planned to remove local payment method support. It required existing iDEAL Sources integrations to migrate to the Payment Methods API.

## Key takeaways and detail locators

- The guide required Dashboard activation and compliance with the iDEAL Terms of Service. It linked to migration guidance and a separate iDEAL guide for current APIs without specifying a removal date. (L9–15)
- The customer initiated a single-use push payment. Integrations could create a Source with the iDEAL Bank Element, a custom Stripe.js form or the server-side endpoint. Custom and server-side creation used `type=ideal`, a positive integer amount in the smallest currency unit, `currency=eur` and `redirect[return_url]`. Optional `ideal[bank]` allowed a direct bank redirect. Bank values and creation errors appear at L111–138. (L17–42)
- A statement descriptor was required before authentication. The account descriptor applied by default. A custom descriptor had to be supplied at Source creation and had no effect on a later charge request. (L88–107)
- The integration redirected the customer to `redirect[url]` while the Source was `pending`. The return URL applied regardless of authorization outcome. Stripe populated the GET parameters `source`, `livemode` and `client_secret`, overriding matching names. The client secret helped confirm the returning customer’s identity because Source IDs were not secret. (L142–152)
- The guide covered iOS and Android SDKs and specified the app’s URI scheme for the return URL. Without the mobile SDKs, the redirect had to open in the device’s native browser. iDEAL prohibited in-app web views and containers. (L82–84, L154–158)
- Webhooks were required for Source and Charge status notifications. Readiness was asynchronous and could follow the customer’s return, or the customer might never return. The `source.chargeable` handler could submit the Source ID as `source` to `/v1/charges`. Declined authentication produced `source.failed`. The Source could not fund recurring or additional payments. (L172–202)
- After authentication, the Charge normally succeeded immediately unless an unexpected error occurred. Stripe recommended using `charge.succeeded` to notify the customer of payment completion and order confirmation. (L204–214)
- The guide described no dispute process that could cause a chargeback and withdrawal from the Stripe account. Refund requests were limited to 180 days from the original charge. (L216–222)
- A `pending` Source expired after one hour without authentication. A `chargeable` Source had to be used within six hours of becoming chargeable. Cancellation triggered `source.canceled` and automatically refunded any authenticated payment without transferring funds to the merchant’s account. The guide instructed the integration to cancel the order and notify the customer on receipt of that event. (L186–188, L224–228)

## Related

- [[stripe]]
- [[stripe-sources]]

## Raw Sources

- [[raw/stripe-sources-ideal-2026-11-07|sources/ideal · 2026-11-07]]
