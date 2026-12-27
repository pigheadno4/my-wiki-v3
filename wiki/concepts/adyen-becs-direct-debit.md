---
title: "Adyen BECS Direct Debit (Australia)"
type: concept
category: technology
tags: [adyen, becs, direct-debit, australia, checkout]
---

## What the Component does

Adyen Web 6.50.0 introduces `BECS` for Australian Direct Debit (`directdebit_AU`). The example uses `countryCode: 'AU'` on Checkout and constructs `new BECS(checkout, componentConfiguration)`. The SDK maps the payment type to this Component. A local export does not establish that a merchant can offer it. Check the methods returned for that checkout. [[source-github-adyen-web]]

## Form and submission

The form requires an account holder name, a six-digit bank-state-branch number (BSB), a four-to-nine-digit account number and an email address. It shows the mandate above Confirm. The optional `data` and `placeholders` properties configure the form; optional TypeScript properties do not make those fields optional at validation.

Keep the BSB and account number as strings. The Component displays a BSB such as `012-345` but submits `012345` under `paymentMethod.bankBranchCode`. The holder name and account number travel alongside it, while `shopperEmail` is a sibling of `paymentMethod`. Forwarding only the nested object loses the email. [[source-github-adyen-web]]

## Result and agreement

In 6.50.0 a truthy `url` selects the result panel instead of the input form. The panel links to the authorised request at that URL and separately to Adyen's service agreement. Its `voucher-presented` action reports display, not a successful debit or settlement. The example uses a placeholder URL to demonstrate this UI without a transaction.

In 6.51.0 the **input form** also links the Direct Debit Request Service Agreement inside its translated mandate. This uses an SDK constant, not the `url` that selects the result screen or the payment method's optional [[adyen-web-disclaimers]] message. Check custom mandate translations for the link position. [[source-github-adyen-web]]

## Sources

- [[source-github-adyen-web]] and [[changelog-github-adyen-web]]: implementation and release evidence.
- [[adyen-online-payments]]: client, server and payment-status responsibilities.
