---
title: "Stripe — Deprecated Przelewy24 payments with Sources"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/sources/p24"
raw_files:
  - "stripe-sources-p24-2026-11-07.md"
tags: [stripe, sources]
---

## Overview

The November 7, 2026 guide documented the deprecated Przelewy24 Source-to-Charge integration for Stripe users in Europe and the United States accepting payments from customers in Poland. It described a single-use, redirect-based payment flow and required existing integrations to migrate to the Payment Methods API.

## Key takeaways and detail locators

- Stripe planned to remove Sources support for local payment methods. The guide pointed to the Payment Intents and Payment Methods migration guide and the replacement Przelewy24 payments guide. The legacy flow required Dashboard activation. (L9–22)
- Integrations could create a `p24` Source through Stripe.js on the client or the Source creation endpoint on the server. Payments required EUR or PLN, a positive integer amount in the smallest currency unit, the account holder’s email and a return URL. (L28–42)
- A custom statement descriptor had to be supplied at Source creation before authentication. Supplying it on the subsequent Charge had no effect. (L102–108)

> [!warning] Contradiction
> The example showed a `p24[reference]` value while both the Source and redirect were still `pending`. The prose said the unique reference was stored upon customer approval. The guide therefore did not establish when the reference first became available. (L83–94, L106)

- The customer authorized the push payment through a bank redirect. The return URL received customers after either outcome. The `client_secret` helped confirm that the returning customer initiated the Source, whose ID was not secret. Mobile integrations without Stripe’s mobile SDKs had to open the redirect in the device’s native browser. (L24–26, L121–139)
- The guide required webhooks for Source and Charge status notifications. A `pending` Source could not be charged. Authorization could make it `chargeable` asynchronously after the customer returned, and some customers never returned. Declining authentication produced `source.failed`. The `source.chargeable` handler could submit the Source ID to create a Charge. The Source could not support recurring or additional payments. (L123–125, L153–183)
- After authentication, the Charge normally succeeded immediately unless an unexpected error occurred. Stripe recommended using `charge.succeeded` to notify the customer of payment completion and order confirmation. (L185–193)
- The guide described no dispute process that could result in a chargeback withdrawing funds from the Stripe account. Refund requests were limited to 180 days from the original charge. (L195–201)
- An unused `pending` Source expired after one hour. A `chargeable` Source expired six hours after becoming chargeable if left uncharged. In the latter case, Stripe automatically refunded the authenticated payment without transferring money into the merchant’s account. The guide instructed merchants to cancel the order and notify the customer on `source.canceled`. (L203–207)

## Related

- [[stripe]]
- [[stripe-sources]]

## Raw Sources

- [[raw/stripe-sources-p24-2026-11-07|sources/p24 · 2026-11-07]]
