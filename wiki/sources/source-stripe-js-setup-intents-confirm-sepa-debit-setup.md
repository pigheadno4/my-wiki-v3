---
title: "Stripe — Confirm SEPA Debit setup"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/js/setup_intents/confirm_sepa_debit_setup"
raw_files:
  - "stripe-js-setup-intents-confirm-sepa-debit-setup-2026-12-29.md"
  - "stripe-js-setup-intents-confirm-sepa-debit-setup-2026-11-07.md"
tags: [stripe, setup-intents]
---

## December 29, 2026 · Confirm SEPA Debit setup

Call `stripe.confirmSepaDebitSetup` with the SetupIntent client secret when the customer submits the SEPA Direct Debit form. Confirmation requires an attached PaymentMethod, which Stripe.js can create and attach from collected data.

- Pass an `iban` Element as `data.payment_method.sepa_debit` or a self-collected IBAN as `data.payment_method.sepa_debit.iban`. Both routes require the customer's `billing_details.name` and `billing_details.email` under `payment_method`. Alternatively, pass an existing PaymentMethod ID as `data.payment_method` or omit `data` if one is already attached.
- Confirmation may take several seconds. Stripe recommends preventing resubmission and showing a waiting indicator, then displaying any error to the customer, re-enabling the form and hiding the indicator on error. Consult the integration guide for additional flow requirements.

On November 7, 2026, the self-collected data introduction referred to an `iban` Element despite describing an IBAN account number in an object (L69–86). On December 29, 2026, it explicitly says collection occurs without an `Element`, resolving that ambiguity while retaining the IBAN field and required billing name and email (L69–85).

Evidence — [[raw/stripe-js-setup-intents-confirm-sepa-debit-setup-2026-12-29|Confirm SEPA Debit setup, December 29]] · Confirm SEPA Debit setup L7–31, with payment data from an Element L33–48, with an existing payment method L56–61, with self collected data L69–85.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Stripe.js reference documents using `stripe.confirmSepaDebitSetup` with the SetupIntent client secret when the customer submits the payment form. Confirmation requires an attached PaymentMethod. The method can create and attach one from collected IBAN data, accept an existing PaymentMethod ID or use a PaymentMethod already attached to the SetupIntent.

## Key takeaways and detail locators

- **Confirm SEPA Debit setup (L7–17, L23–31)** — Pass the SetupIntent client secret. You can omit `data` if a PaymentMethod is already attached. The reference directs readers to the integration guide for additional flow requirements and the Setup Intents API for the full parameter list.
- **with payment data from an Element → Data argument properties** — Supply an `iban` Element as `payment_method.sepa_debit`. Both `payment_method.billing_details.name` and `payment_method.billing_details.email` are required.
- **with an existing payment method → Data argument properties** — Pass the existing PaymentMethod ID as `data.payment_method`.
- **with self collected data → Data argument properties** — The field descriptions specify an IBAN account number in `payment_method.sepa_debit.iban` and require the customer's billing name and email.
- **Confirm SEPA Debit setup (L19–21)** — Confirmation may take several seconds. Stripe recommends preventing form resubmission and showing a waiting indicator while confirmation is pending. On an error result, show the customer the error, re-enable the form and hide the indicator.

> **Warning** — The self-collected data introduction repeats the `iban` Element wording, but its `sepa_debit` field description specifies an object containing an `iban` account number. The Element variant separately specifies an `iban` Element.

## Related

- [[stripe]]
- [[stripe-setup-intents]]

## Raw Sources

- [[raw/stripe-js-setup-intents-confirm-sepa-debit-setup-2026-12-29|December 29, 2026 · Confirm SEPA Debit setup]]

- [[raw/stripe-js-setup-intents-confirm-sepa-debit-setup-2026-11-07|js/setup_intents/confirm_sepa_debit_setup · 2026-11-07]]
