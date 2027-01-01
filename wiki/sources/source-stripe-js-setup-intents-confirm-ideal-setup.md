---
title: "Stripe — Confirm iDEAL setup"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/js/setup_intents/confirm_ideal_setup"
raw_files:
  - "stripe-js-setup-intents-confirm-ideal-setup-2026-12-29.md"
  - "stripe-js-setup-intents-confirm-ideal-setup-2026-11-07.md"
tags: [stripe, setup-intents]
---

## December 29, 2026 · Confirm iDEAL setup

Stripe.js `stripe.confirmIdealSetup` confirms a `SetupIntent` using iDEAL bank details to prepare SEPA Direct Debit for future payments. Pass the intent’s `clientSecret` and consult the integration guide for additional requirements.

- Confirmation requires an attached `PaymentMethod`. Supply an existing ID, omit additional data if already attached, or let Stripe.js create and attach one from self-collected `payment_method.ideal.bank` and required `payment_method.billing_details.name` and `email`.
- `options.handleActions` defaults to `true` for automatic authorization redirection, with the customer returning to `return_url` after authentication. Set it to `false` to handle the redirect manually. Stripe recommends preventing resubmission and showing a waiting indicator during the potentially several-second call. On error, show the customer the error, re-enable the form and hide the indicator.

November 7, 2026 documented an `idealBank` Element variant and also referred to that Element in the self-collected instructions (L42–60, L84–97). December 29, 2026 omits the separate Element variant and explicitly describes self-collection without an `Element` (L42–70). Both captures retain the PaymentMethod choices and redirect default (L15–17, L38–40). The documentation change does not establish removal of SDK support.

Evidence — [[raw/stripe-js-setup-intents-confirm-ideal-setup-2026-12-29|Confirm iDEAL setup, December 29]] · Confirm iDEAL setup L7–40, with an existing payment method L42–50, with self collected data L58–77

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Stripe.js reference documents `stripe.confirmIdealSetup` for confirming a SetupIntent using iDEAL bank details to set up SEPA Direct Debit for future payments. It covers PaymentMethod attachment, billing inputs and control of the customer authorization redirect. Additional integration requirements are documented separately.

## Key takeaways and detail locators

- **Confirm iDEAL setup, L7–18.** Pass the SetupIntent's `clientSecret`, with optional `data` and `options`. Confirmation requires an attached PaymentMethod. The method can create and attach one from collected data, accept an existing PaymentMethod ID or use an already attached PaymentMethod without additional data.
- **Confirm iDEAL setup, L9–13 and L24–40.** By default, `handleActions` is `true` and Stripe.js redirects the customer for authorization. After authorization, the customer returns to the specified `return_url`. Set `options.handleActions` to `false` to handle the authorization redirect manually. The reference directs readers to the integration guide for additional requirements.
- **with payment data from an Element → Data argument properties, L46–60.** Supply an `idealBank` Element as `payment_method.ideal`. The customer's `billing_details.name` and `billing_details.email` are required.
- **with an existing payment method → Data argument properties, L72–76.** Supply the existing PaymentMethod's ID as `payment_method`.
- **with self collected data → Data argument properties, L88–104.** The field descriptions specify an `ideal` object containing `bank`, with both billing name and email required. The introductory wording also refers to data collected by an `idealBank` Element, which conflicts with the self-collected variant's field descriptions.
- **Confirm iDEAL setup, L20–22.** Confirmation may take several seconds. Stripe recommends preventing form resubmission and displaying a waiting indicator during that time. On an error result, show the error to the customer, re-enable the form and hide the indicator.

## Related

- [[stripe]]
- [[stripe-setup-intents]]

## Raw Sources

- [[raw/stripe-js-setup-intents-confirm-ideal-setup-2026-12-29|December 29, 2026 · Confirm iDEAL setup]]

- [[raw/stripe-js-setup-intents-confirm-ideal-setup-2026-11-07|js/setup_intents/confirm_ideal_setup · 2026-11-07]]
