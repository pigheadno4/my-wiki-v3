---
title: "Stripe — Confirm a Klarna setup"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/js/setup_intents/confirm_klarna_setup"
raw_files:
  - "stripe-js-setup-intents-confirm-klarna-setup-2026-11-07.md"
tags: [stripe, setup-intents]
---

## Overview

The November 7, 2026 Stripe.js reference documents calling `stripe.confirmKlarnaSetup` when the customer submits a Klarna setup form. The method confirms the `SetupIntent` using its client secret and optional data, then automatically redirects the customer for authorization. After authorization, the customer returns to the specified `return_url`.

## Key takeaways and detail locators

- **Existing payment method** (### with an existing payment method → ### Data argument properties, L31–37). Pass the existing `PaymentMethod` ID as `payment_method`.
- **Self-collected data** (### with self collected data → ### Data argument properties, L55–70). Pass a `payment_method` object. Its `billing_details` must include the customer's `email` and billing `address.country`.
- **Waiting and error recovery** (## Confirm a Klarna setup, L13–15). Confirmation may take several seconds. Stripe recommends preventing form resubmission and showing a waiting indicator during that time. If the method returns an error, show it to the customer, re-enable the form and hide the indicator.
- **Attached payment method** (### with an attached PaymentMethod, L45–51). The capture provides only an example title for this case.

## Related

- [[stripe]]
- [[stripe-setup-intents]]

## Raw Sources

- [[raw/stripe-js-setup-intents-confirm-klarna-setup-2026-11-07|js/setup_intents/confirm_klarna_setup · 2026-11-07]]
