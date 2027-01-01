---
title: "Stripe — Requirements for online Bacs Direct Debit mandate collection"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/bacs-debit/mandate-collection-requirements"
raw_files:
  - "stripe-payments-bacs-debit-mandate-collection-requirements-2026-11-07.md"
tags: [stripe, bacs-direct-debit]
---

## Overview

The November 7, 2026 guide specifies what Stripe users must collect and display when hosting their own online Bacs Direct Debit mandate forms. Obtain the payer’s agreement with a checkbox beside this exact wording: `I understand that [Merchant Name] has partnered with Stripe, who collects Direct Debits on behalf of [Merchant Name] and confirm that I am the account holder and the only person required to authorize debits from this account.` Display the two-working-day advance notice period and explain on the final screen that Direct Debit Instruction setup is complete and email confirmation will follow within three working days.

## Key takeaways and detail locators

- **Payer information** (L15–19) — Collect the bank or building society account number, sort code, account holder name and billing address. Collect the billing address only if it has not already been provided. Use the prescribed checkbox wording to obtain the payer’s agreement.
- **Merchant contact details** (L28–29) — Display a postal address, a customer support email address or both, plus a general inquiries or customer service contact number.
- **Advance notice and identification** (L30–32) — Display the advance notice period of 2 working days, the company name that will appear against the Direct Debit on the payer’s bank statement, and a hyperlink to or an unedited copy of [Stripe’s Direct Debit guarantee](https://stripe.com/legal/bacs-direct-debit-guarantee).
- **Review and confirmation** (L33–34) — Show the entered bank details so the payer can confirm them. The final screen must explain that Direct Debit Instruction setup is complete and that email confirmation will follow within 3 working days.

## Related

- [[stripe]]
- [[stripe-bacs-direct-debit]]

## Raw Sources

- [[raw/stripe-payments-bacs-debit-mandate-collection-requirements-2026-11-07|payments/bacs-debit/mandate-collection-requirements · 2026-11-07]]
