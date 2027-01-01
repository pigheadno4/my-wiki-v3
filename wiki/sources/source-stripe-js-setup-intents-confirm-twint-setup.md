---
title: "Stripe — Stripe.js — Confirm TWINT setup"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/js/setup_intents/confirm_twint_setup"
raw_files:
  - "stripe-js-setup-intents-confirm-twint-setup-2026-11-07.md"
tags: [stripe, setup-intents]
---

## Overview

The November 7, 2026 Stripe.js reference documents `stripe.confirmTwintSetup` for confirming a SetupIntent when the customer submits a TWINT setup form. By default, Stripe.js redirects the customer for authorization. After authorization, the customer returns to the specified `return_url`.

## Key takeaways and detail locators

- `Confirm TWINT setup` (L7–11, L17–27) — Pass the SetupIntent’s client secret as `clientSecret`. The `data` and `options` arguments are optional.
- `with a new PaymentMethod` → `Data argument properties` — Pass collected data as a `payment_method` object with `type` set to `twint`.
- `with an existing payment method` → `Data argument properties` — Pass the existing PaymentMethod’s ID as `payment_method`.
- `with an attached PaymentMethod` → `Data argument properties` — The reference lists only `return_url` for this case. All three cases list `return_url` as the destination after authorization.
- `Confirm TWINT setup` (L29–33) — `options.handleActions` defaults to `true`. Set it to `false` to handle the authorization redirect manually.
- `Confirm TWINT setup` (L13–15) — While waiting for authorization, prevent form resubmission and show a waiting indicator. If the method returns an error, display it to the customer, re-enable the form and hide the indicator.

## Related

- [[stripe]]
- [[stripe-setup-intents]]

## Raw Sources

- [[raw/stripe-js-setup-intents-confirm-twint-setup-2026-11-07|js/setup_intents/confirm_twint_setup · 2026-11-07]]
