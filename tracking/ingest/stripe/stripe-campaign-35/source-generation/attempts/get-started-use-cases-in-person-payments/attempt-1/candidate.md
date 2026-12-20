---
title: "Stripe Direct-Retail In-Person Payments"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/use-cases/in-person-payments"
raw_files:
  - "stripe-get-started-use-cases-in-person-payments-2026-11-07.md"
tags: [stripe, terminal, in-person, server-driven, sandbox]
---

## Direct-retail server-driven setup

The November 7 guide recommends an S700 or S710 reader with a custom server-driven POS. A backend authenticates to Stripe to create payments and control the reader. The same guide points to two ready-made alternatives: standalone mode on a reader in public preview, and the Stripe Terminal app in private preview on supported iPhone or Android devices (raw lines 5–24).

The merchant setup includes a Stripe account, verified email and server-side API credentials. Start in sandbox with a simulated reader if hardware is unavailable. For hardware testing or live acceptance, connect the physical reader through Wi-Fi or docked Ethernet. Register its serial number to a location in the Dashboard. Serial registration permits re-registration without using the physical reader to generate a pairing code. The guide points to List Readers and location or serial identification to choose the reader the POS should target (raw lines 13–24, 27–34 and 38–67).

## Payment flow and example limits

Create a PaymentIntent, send its ID to the target reader's `process_payment_intent` operation for authorization, and inspect the `terminal.reader.action_succeeded` and `terminal.reader.action_failed` webhooks for the reader action. With manual capture, a separate PaymentIntent capture request follows collection and authorization (raw lines 69–99).

The guide introduces the flow with SDK wording and illustrates direct REST calls. Its create fixture uses `allowed_payment_method_types[]=card_present` and `capture_method=manual`. The existing [[source-stripe-terminal-collect-card-payment#Universal payment flow|collection summary]] uses `payment_method_types`. The fixture has no explicit API version header or execution result. Preserve its field spelling as an example and consult the separate API and [[source-stripe-terminal-collect-card-payment#Server-driven specifics|server-driven collection]] routes for the chosen implementation (raw lines 69–99).

## Sandbox testing and live re-registration

Physical test cards work with Stripe's pre-certified readers in sandbox and cause an error in live mode. The guide lists amount suffixes for approval, specific declines and PIN flows. Use the two rightmost amount digits for a zero-decimal currency. Canadian Interac and Australian eftpos have separate physical or simulated test cards. Interac physical testing excludes contactless and documents selected partial-refund decline amounts (raw lines 101–140).

Before taking real payments, activate the account, create a location in live mode and re-register the reader at that location (raw lines 142–157).

## Related Pages

- [[stripe]]
- [[stripe-terminal#Integration Paths]]
- [[source-stripe-terminal-setup-reader-s700-s710#Stripe Terminal: Set Up Stripe Reader S700/S710]]
- [[source-stripe-terminal-collect-card-payment#Server-driven specifics]]
- [[source-stripe-terminal-testing#Physical test card (sandbox only)]]

## Raw Sources

- [[raw/stripe-get-started-use-cases-in-person-payments-2026-11-07|November 2026 direct-retail Terminal guide]]
