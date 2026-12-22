---
title: "Stripe — Confirm a Cash App Pay setup with Stripe.js"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/js/setup_intents/confirm_cashapp_setup"
raw_files:
  - "stripe-js-setup-intents-confirm-cashapp-setup-2026-11-07.md"
tags: [stripe, setup-intents]
---

## Overview

The November 7, 2026 Stripe.js reference documents `stripe.confirmCashappSetup` for confirming a SetupIntent in the browser to record the customer’s authorization for future Cash App Pay payments. The integration can take over QR code display or the authorization redirect.

## Key takeaways and detail locators

- **Arguments (L7, L21–30).** The method requires the SetupIntent’s `clientSecret`. The `data` and `options` arguments are optional. `data.return_url` specifies where the customer goes after completing authentication. The reference does not specify when this URL is required.
- **Payment method (L11–14, L26–28).** Confirmation requires a PaymentMethod attached to the SetupIntent. The method can create and attach a new one automatically. `data.payment_method` accepts an existing PaymentMethod ID or an object of collected data. If a PaymentMethod is already attached, the client secret alone is sufficient to call the method.
- **Customer actions (L33–36).** Set `options.handleActions` to `false` to handle Cash App Pay QR code display or the authorization redirect yourself.
- **Form handling (L17–19).** Confirmation may take several seconds. Stripe recommends preventing resubmission and showing a waiting indicator while it runs. If the method returns an error, show it to the customer, re-enable the form and hide the indicator.

## Related

- [[stripe]]
- [[stripe-setup-intents]]

## Raw Sources

- [[raw/stripe-js-setup-intents-confirm-cashapp-setup-2026-11-07|js/setup_intents/confirm_cashapp_setup · 2026-11-07]]
