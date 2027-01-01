---
title: "Stripe — Confirm a PayTo setup"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/js/setup_intents/confirm_payto_setup"
raw_files:
  - "stripe-js-setup-intents-confirm-payto-setup-2026-11-07.md"
tags: [stripe, setup-intents]
---

## Overview

The November 7, 2026 Stripe.js reference documents calling `stripe.confirmPayToSetup` with the SetupIntent client secret when the customer submits the setup form. The method confirms the SetupIntent and requests customer authorization for the PayTo agreement. Authorization may take time.

## Key takeaways and detail locators

- **PaymentMethod attachment** (`Confirm a PayTo setup`, L12–14 and L24–29). Confirmation requires an attached PaymentMethod. Pass an existing ID in `data.payment_method` or supply creation data so Stripe.js can create and attach a new PaymentMethod. If one is already attached, the client secret alone is sufficient.
- **New PayTo details** (`with a new PaymentMethod` → `Data argument properties`, L41–51). Under `payment_method.payto`, provide either `pay_id` or both `account_number` and `bsb_number`. PayID also requires `payment_method.billing_details.email`.
- **Polling** (`Confirm a PayTo setup`, L31–35). `options.handleActions` defaults to `true`. Set it to `false` to handle polling for SetupIntent updates manually.
- **Waiting and error handling** (`Confirm a PayTo setup`, L17–19). While waiting for customer authorization, Stripe recommends preventing form resubmission and showing a waiting indicator. If the method returns an error, show it to the customer, re-enable the form and hide the indicator.

## Related

- [[stripe]]
- [[stripe-setup-intents]]

## Raw Sources

- [[raw/stripe-js-setup-intents-confirm-payto-setup-2026-11-07|js/setup_intents/confirm_payto_setup · 2026-11-07]]
