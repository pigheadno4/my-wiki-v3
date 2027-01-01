---
title: "Stripe — Handle card setup"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-setup-intents]
canonical_url: "https://docs.stripe.com/js/deprecated/handle_card_setup"
raw_files:
  - "stripe-js-deprecated-handle-card-setup-2026-12-29.md"
  - "stripe-js-deprecated-handle-card-setup-2026-11-07.md"
---

## December 29, 2026 · Handle card setup

Starting with Stripe.js `dahlia`, calling `stripe.handleCardSetup` throws an error. Integrations using the legacy variation without an `Element` should migrate to `stripe.confirmCardSetup` and review its revised arguments.

The legacy browser call used the `SetupIntent` client secret to advance setup when a card was already attached or the integration wanted to attach an existing card. The signature marks `data` optional. The request fields describe `payment_method` for an existing `PaymentMethod` and `payment_method_data` for additional details, with only one of the two required (lines 7–13 and 23–37).

The legacy call could take several seconds and trigger a 3D Secure modal. Stripe advised preventing resubmission, showing a waiting indicator, announcing success or errors accessibly and restoring the form on an error result (lines 15–21).

On November 7, 2026, Stripe said it had no plans to remove support for `handleCardSetup` (line 9). On December 29, 2026, it replaced that assurance with an explicit warning that the call throws starting in Stripe.js `dahlia` (line 9). Both captures describe the rename to `confirmCardSetup` and slight argument changes as preserving the method’s behavior. The legacy existing-card conditions and input guidance remain unchanged (both dates, lines 11–13 and 23–37). The edit clarifies SDK compatibility without establishing a December rollout date.

Evidence — [[raw/stripe-js-deprecated-handle-card-setup-2026-12-29|Handle card setup, December 29]] · Handle card setup, lines 7–13 for the legacy signature, Dahlia warning and existing-card conditions, lines 15–21 for form handling and 3D Secure, and lines 23–37 for request inputs.

## Related

[[stripe]] · [[stripe-setup-intents]]

## Raw Sources

- [[raw/stripe-js-deprecated-handle-card-setup-2026-12-29|December 29, 2026 · Handle card setup]]

- [[raw/stripe-js-deprecated-handle-card-setup-2026-11-07|Previous November 7 capture for comparison]]

