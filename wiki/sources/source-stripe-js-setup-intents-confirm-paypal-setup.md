---
title: "Stripe — Stripe.js — Confirm a PayPal setup"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/js/setup_intents/confirm_paypal_setup"
raw_files:
  - "stripe-js-setup-intents-confirm-paypal-setup-2026-11-07.md"
tags: [stripe, setup-intents]
---

## Overview

The November 7, 2026 Stripe.js reference documents calling `stripe.confirmPayPalSetup` when the customer submits the PayPal setup form. The method confirms the `SetupIntent` and automatically redirects the customer for authorization. After authorization, the customer returns to the specified `return_url`.

## Key takeaways and detail locators

- **Arguments** (Confirm a PayPal setup, L7 and L17–27). Pass the SetupIntent’s `clientSecret` as a string. The `data` object is optional.
- **New and existing payment methods** (`with a new PaymentMethod` and `with an existing payment method`, under each `Data argument properties` heading). The new method section lists `return_url`. The existing method section also lists `payment_method`, the ID of an existing `PaymentMethod`. Neither section explicitly marks these properties as required.
- **Attached payment method** (`with an attached PaymentMethod`, `Example`). The capture provides only an example title for this variant, with no argument details.
- **Waiting and error recovery** (Confirm a PayPal setup, L13–15). The call may take several seconds. Stripe recommends preventing form resubmission and showing a waiting indicator. If the call returns an error, show it to the customer, re-enable the form and hide the indicator.

## Related

- [[stripe]]
- [[stripe-setup-intents]]

## Raw Sources

- [[raw/stripe-js-setup-intents-confirm-paypal-setup-2026-11-07|js/setup_intents/confirm_paypal_setup · 2026-11-07]]
