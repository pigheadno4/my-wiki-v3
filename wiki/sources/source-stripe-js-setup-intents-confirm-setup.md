---
title: "Stripe — Stripe.js — Confirm a setup"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/js/setup_intents/confirm_setup"
raw_files:
  - "stripe-js-setup-intents-confirm-setup-2026-11-07.md"
tags: [stripe, setup-intents]
---

## Overview

The November 7, 2026 Stripe.js web reference documents client-side SetupIntent confirmation with `stripe.confirmSetup`, using Payment Element data or manually supplied `confirmParams`. The method attempts required authentication or authorization actions. Successful confirmation redirects by default, with separate success handling available through `redirect: "if_required"`.

## Key takeaways and detail locators

- **Confirmation and form handling** (## Confirm a setup, L7–16). Required actions can include a 3DS dialog or a redirect for bank authorization. Confirmation may take several seconds. Disable resubmission and show a waiting indicator while pending. On an error result, display the error, re-enable the form and hide the indicator.
- **Conditional inputs** (## Confirm a setup, L18–26). Collecting payment details before creating an Intent requires both `elements` and `clientSecret`. Otherwise, `elements` is required when `clientSecret` is omitted, and `clientSecret` is required unless the supplied Elements instance contains a client secret. Use the Elements instance that created the Payment Element.
- **Confirmation parameters** (## Confirm a setup, L27–32). `confirmParams` passes parameters to the Stripe API. `return_url` identifies the destination after authentication. A previously collected ConfirmationToken ID supplied as `confirmation_token` is mutually exclusive with `elements`.
- **Payment method data and precedence** (## Confirm a setup, L33–42). Additional `payment_method_data` fields merge with data collected from the Element. Billing details collected by Elements override manually supplied values. Supply billing fields configured as `never` through `payment_method_data.billing_details`. An explicit `allow_redisplay` overrides the Elements value governing whether the payment method can appear in subsequent checkout flows.
- **Successful confirmation** (## Confirm a setup, L45–50). By default, Stripe.js redirects to `return_url` after success. With `redirect: "if_required"`, it redirects only when the customer chooses a redirect-based payment method. Handle the two success paths separately. Successful confirmation of a non-redirect-based method resolves with `{setupIntent}` under this option.

## Related

- [[stripe]]
- [[stripe-setup-intents]]

## Raw Sources

- [[raw/stripe-js-setup-intents-confirm-setup-2026-11-07|js/setup_intents/confirm_setup · 2026-11-07]]
