---
title: "Stripe — Bacs Direct Debit email notification requirements"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/bacs-debit/email-customization"
raw_files:
  - "stripe-payments-bacs-debit-email-customization-2026-11-07.md"
tags: [stripe, bacs-direct-debit]
---

## Overview

The November 7, 2026 guide specifies how businesses can send their own Bacs Direct Debit signup confirmations and advance notices. It covers Stripe’s design approval process, the custom SUN prerequisite for disabling Stripe emails, mandatory content, webhook timing and exceptions for combined notices and fixed recurring payments.

## Key takeaways and detail locators

- **Approval process** — A custom service user number (SUN) must be assigned to your account to disable Stripe’s Bacs notification emails. Submit screenshots of your email designs to Stripe for approval. Once approved and ready to send compliant notifications, check the Dashboard email settings and turn off Stripe’s Bacs notifications if enabled.
- **Confirmation of signup** — Send confirmation as soon as you collect payment details, on `checkout.session.completed` for `bacs_debit`. Include a heading confirming setup of the Direct Debit Instruction, instructions to check the details, the payer’s account name, account number with all but the last four digits masked, bank sort code, cancellation rights and the unedited Stripe Direct Debit Guarantee with its logo.
- **Confirmation of signup** and **Advanced notice** — Both emails require the mandate reference, your customized Business Display Name, contact telephone number and email address.
- **Advanced notice** — Send notice 2 days before each charge, on `payment_intent.processing` for `bacs_debit`. Include the total debit amount and full due date (day, month and year). The guide states that the due date is 2 business days after Stripe creates the PaymentIntent.
- **Bacs Direct Debit email notification requirements** and **Advanced notice** — If both the recurring amount and schedule remain unchanged, only one advance notice is required before the first payment. Include the collection frequency when foregoing individual notices for these payments.
- **Advanced notice** — When collecting a mandate and payment simultaneously and sending separate emails, wait for mandate acceptance before sending advance notice. The guide identifies acceptance through `mandate.updated` with `payment_method_details.type` set to `bacs_debit` and `payment_method_details.bacs_debit.network_status` changing from `pending` to `accepted`.
- **Confirmation of signup incorporating an Advanced notice** — Combine the emails only if the first payment will be collected within one month of mandate collection. Send the combined email immediately upon collecting payment details, on `checkout.session.completed` for `bacs_debit`. Include both sets of required information and a heading confirming the Direct Debit Instruction setup and future payment schedule. If the first collection is more than one month away, send separate emails.

> [!warning] Contradiction
> The November 7 customization guide qualifies the general notice rule. When both the recurring amount and schedule stay unchanged, one advance notice before the first payment can cover subsequent debits. Include the collection frequency.

## Related

- [[stripe]]
- [[stripe-bacs-direct-debit]]

## Raw Sources

- [[raw/stripe-payments-bacs-debit-email-customization-2026-11-07|payments/bacs-debit/email-customization · 2026-11-07]]
