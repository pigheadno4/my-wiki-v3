---
title: "Stripe — Handle card setup with an Element"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-setup-intents]
canonical_url: "https://docs.stripe.com/js/deprecated/handle_card_setup_element"
raw_files:
  - "stripe-js-deprecated-handle-card-setup-element-2026-12-29.md"
  - "stripe-js-deprecated-handle-card-setup-element-2026-11-07.md"
---

## December 29, 2026 · Handle card setup with an Element

Starting in Stripe.js `dahlia`, calling the deprecated `stripe.handleCardSetup` Element overload throws an error. Migrate to `stripe.confirmCardSetup` and adjust the arguments.

The legacy browser integration called `stripe.handleCardSetup(clientSecret, element, data?)` when the customer submitted the form. It used the SetupIntent client secret and a `card` or `cardNumber` Element to create a payment method, accepted optional `data.payment_method_data.billing_details`, confirmed the SetupIntent and handled 3DS or other required next actions (lines 7–13 and 23–34).

Stripe advised preventing resubmission and showing a waiting indicator during the potentially several-second operation. On an error result, display the error, restore the form and hide the indicator. A 3DS challenge could appear in a modal, so ensure assistive technologies announce success or error messages after completion (lines 15–21).

On November 7, 2026, Stripe said it had no plans to remove support for `handleCardSetup` (line 9). On December 29, 2026, it replaced that assurance with an explicit warning that calling the method throws starting in Stripe.js `dahlia` (line 9). Both captures describe the rename to `confirmCardSetup` and adjusted arguments as preserving the intended behavior. Both retain the historical Element flow and automatic handling of required next actions (lines 7–13). The edit clarifies the SDK version boundary without establishing when a particular integration began using that version.

Evidence — [[raw/stripe-js-deprecated-handle-card-setup-element-2026-12-29|Handle card setup with an Element, December 29]] · Handle card setup with an Element, lines 7–13 for the signature, version warning and confirmation flow, lines 15–21 for form recovery and accessibility, and lines 23–34 for inputs.

## Related

[[stripe]] · [[stripe-setup-intents]]

## Raw Sources

- [[raw/stripe-js-deprecated-handle-card-setup-element-2026-12-29|December 29, 2026 · Handle card setup with an Element]]

- [[raw/stripe-js-deprecated-handle-card-setup-element-2026-11-07|Previous November 7 capture for comparison]]

