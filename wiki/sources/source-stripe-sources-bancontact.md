---
title: "Stripe — Bancontact payments with Sources"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/sources/bancontact"
raw_files:
  - "stripe-sources-bancontact-2026-11-07.md"
tags: [stripe, sources]
---

## Overview

The November 7, 2026 guide documented legacy Bancontact payments from Belgian customers to Stripe users in Europe and the United States. Stripe had deprecated Sources, planned to remove support for local payment methods and required existing Bancontact Sources integrations to migrate to the Payment Methods API. The guide linked to Bancontact payments for current API guidance (lines 9–15).

## Key takeaways and detail locators

- The guide required Dashboard activation and compliance with the Bancontact Terms of Service. Integrations could create a single-use Source with Stripe.js on the client or through the server-side endpoint. The amount had to be a positive integer in euro cents, with a 1 EUR minimum. The Source could not support recurring or additional payments (lines 13–19, 23–35, 194).
- The customer followed `redirect[url]` to authorize the payment with their bank. A `pending` Source could not be charged. The return redirect occurred regardless of authorization outcome. Stripe supplied `source`, `livemode` and `client_secret` as GET parameters. The client secret helped confirm the returning customer’s identity because Source IDs were not secret. Mobile integrations without Stripe’s SDKs had to open the redirect in the device’s native browser (lines 134–150).
- The guide required webhooks for Source and Charge status changes. Authorization could make the Source `chargeable` asynchronously after the customer returned, and customers could close the browser without returning. A declined authorization produced `source.failed`. The `source.chargeable` handler could submit the Source ID in a charge request (lines 164–192).
- Charge confirmation was synchronous. After authentication, the charge was expected to succeed immediately unless an unexpected error occurred. Stripe recommended waiting for `charge.succeeded` to notify the customer and confirm the order (lines 196–206).
- An unused `chargeable` Source expired after six hours. A `pending` Source expired after one hour without authentication. Cancellation automatically refunded any authenticated payment without transferring funds to the merchant. On `source.canceled`, the merchant was to cancel the order and notify the customer (lines 178–180, 216–220).
- The guide described no dispute process that could produce a chargeback and withdrawal from the Stripe account. It limited refund submissions to 180 days from the original charge (lines 208–214).

> [!warning] Contradiction
> The legacy Sources guide specified a 1 EUR minimum and a 180-day refund window (lines 28–30, 214). The November Bancontact overview specified 0.50 EUR and 730 days. These differing figures belong to their respective guides and do not establish which limits apply to a live integration.

## Related

- [[stripe]]
- [[stripe-sources]]

## Raw Sources

- [[raw/stripe-sources-bancontact-2026-11-07|sources/bancontact · 2026-11-07]]
