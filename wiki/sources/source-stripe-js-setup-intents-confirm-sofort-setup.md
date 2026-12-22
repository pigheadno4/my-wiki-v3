---
title: "Stripe — Confirm Sofort setup"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/js/setup_intents/confirm_sofort_setup"
raw_files:
  - "stripe-js-setup-intents-confirm-sofort-setup-2026-11-07.md"
tags: [stripe, setup-intents]
---

## Overview

The November 7, 2026 Stripe.js reference documents `stripe.confirmSofortSetup(clientSecret, data?, options?)` for confirming a SetupIntent in the browser using SOFORT bank details to set up SEPA Direct Debit for future payments. It covers payment method attachment, required billing details and authorization redirects.

## Key takeaways and detail locators

- **Confirm Sofort setup, L7–13** — Pass the SetupIntent's client secret. By default, Stripe.js redirects the customer to authorize the transaction and returns them to `return_url` after authorization. The reference directs readers to the integration guide for additional flow requirements.
- **Confirm Sofort setup, L15–18** — Confirmation requires an attached PaymentMethod. Stripe.js can create and attach one from collected data or accept an existing PaymentMethod ID. If a PaymentMethod is already attached, the integration can omit additional data.
- **Confirm Sofort setup, L20–22** — Confirmation may take several seconds. Stripe recommends preventing form resubmission and displaying a waiting indicator while it runs. On error, show the customer the error, re-enable the form and hide the indicator.
- **Confirm Sofort setup, L36–40** — `options.handleActions` defaults to `true`. Set it to `false` to handle the authorization redirect manually.
- **with an existing payment method → Data argument properties, L44–50** — Supply the existing PaymentMethod ID in `payment_method`. `return_url` identifies the destination after authentication.
- **with self collected data → Data argument properties, L60–75** — Supply a `payment_method` object. `country` identifies the country where the customer's bank is located. The reference explicitly requires `billing_details.name` and `billing_details.email`.

## Related

- [[stripe]]
- [[stripe-setup-intents]]

## Raw Sources

- [[raw/stripe-js-setup-intents-confirm-sofort-setup-2026-11-07|js/setup_intents/confirm_sofort_setup · 2026-11-07]]
