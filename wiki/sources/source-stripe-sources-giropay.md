---
title: "Stripe — Deprecated giropay payments with Sources"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/sources/giropay"
raw_files:
  - "stripe-sources-giropay-2026-11-07.md"
tags: [stripe, sources]
---

## Overview

The November 7, 2026 capture documented the deprecated giropay Sources integration for Stripe users in Europe and the United States accepting euro payments from customers in Germany. It described bank authorization, webhook-driven charge creation and expiration refunds. Stripe directed existing integrations to migrate to the Payment Methods API.

## Key takeaways and detail locators

> [!warning] Contradiction
> The legacy guide described accepting giropay after Dashboard activation and compliance with giropay terms (L20–26). The separate giropay payments overview reported a June 30, 2024 cutoff for onboarding and transactions. These historical instructions do not establish continued availability.

- Stripe had deprecated Sources and planned to remove support for local payment methods. The guide identified the Payment Intents and Payment Methods migration guide and the giropay payments overview as its replacements (L9–18).
- The integration created a single-use, push-based Source through Stripe.js with a publishable key or through the server-side endpoint. It supplied `giropay`, a positive integer amount in the smallest currency unit, `eur`, the account holder’s full name and a return URL. The Source could not support recurring or additional payments (L24–41, L195).
- A statement descriptor was required before authentication and could contain up to 35 characters. The account descriptor applied by default. A custom descriptor had to be set at Source creation. Setting it on the subsequent charge had no effect (L105–124). Source creation errors and suggested responses appear at L126–133.
- The customer followed `redirect[url]` to authorize the pending Source with their bank. The return redirect occurred on either success or failure. Stripe supplied `source`, `livemode` and `client_secret` as GET parameters, overriding matching names. The client secret helped confirm the returning customer’s identity because Source IDs were not secret (L135–147). Mobile return schemes and test-only redirect options appear at L149–161.
- Authorization could make the Source `chargeable` asynchronously after the customer returned, and some customers never returned. The guide required webhooks to track Source and Charge changes. A decline produced `source.failed`. The `source.chargeable` handler could submit the Source ID to create the charge (L165–195).
- Once authenticated, the charge was expected to succeed immediately unless an unexpected error occurred. Stripe recommended using `charge.succeeded` to confirm the order to the customer (L197–207).
- The guide described bank disputes as handled internally without Dashboard dispute information or a chargeback withdrawing Stripe account funds. Refund requests were limited to 180 days from the original charge (L209–215).
- An unused chargeable Source expired after six hours. A pending Source unused for authentication expired after one hour. Cancellation automatically refunded any authenticated payment without transferring funds to the merchant. The guide directed the merchant to cancel the order and notify the customer upon `source.canceled` (L217–221).

## Related

- [[stripe]]
- [[stripe-sources]]

## Raw Sources

- [[raw/stripe-sources-giropay-2026-11-07|sources/giropay · 2026-11-07]]
