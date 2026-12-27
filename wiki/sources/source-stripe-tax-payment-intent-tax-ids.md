---
title: "Stripe — Collect customer tax IDs with Payment Intents"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/payment-intent/tax-ids"
raw_files:
  - "stripe-tax-payment-intent-tax-ids-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described how to collect business tax IDs with the Tax ID Element in a Payment Intents integration, save and redisplay them with a CustomerSession, and handle verification separately from Stripe Tax calculations. It also covered SetupIntent confirmation.

## Key takeaways and detail locators

- Merchants had to ensure that customers supplied only business tax IDs, even where personal IDs had similar formats. The Element could also collect the legal business name for invoices. (L7–15)
- An optional `CustomerSession` gave the client temporary access to customer data without exposing the secret API key. The Customer v1 example used `2026-10-28.preview` and enabled the Tax ID Element, `tax_id_redisplay` and `tax_id_save`. Without a session, the Element supported collection and manual access through `getValue`, with no built-in saving or redisplay. (L17–46)
- The server created a PaymentIntent or SetupIntent with the customer reference when using a session. Intent creation required no tax-ID-specific parameters. The client initialized Elements with the Intent client secret and, for saving and redisplay, `customerSessionClientSecret`. The optional Address Element let Stripe determine ID type and visibility from the address. (L48–90, L114–116)
- On submission, `confirmPayment` or `confirmSetup` included the tax ID information. The guide tied saving to the Customer to appropriate session permissions and successful payment. Confirmation checked format only. The merchant remained responsible for the validity of customer information. (L62, L118–143, L149–151)
- Stripe described automatic asynchronous government checks for Australian ABNs, EU VAT numbers and GB VAT numbers. For a Customer, the `customer.tax_id.updated` snapshot event exposed `data.object.verification.status`. For a customer-configured Account, the `v1.customer.tax_id.updated` thin event required retrieving the Tax ID identified by `related_object` and reading `verification.status`. (L153–158)
- Status could be `pending`, `verified`, `unverified` or `unavailable`. Merchants had to decide how to handle `unverified` under their compliance requirements and manually verify IDs when automatic validation was `unavailable`. (L160–162)
- Optional real-time government checks for the same three ID types required a Tax Complete subscription or Tax Custom pricing. The example set `verification.taxId.mode` to `if_supported`. Results appeared inline as the customer typed, surfaced in `change` through `verification.taxId.status` and affected the Element’s `complete` state. A database outage triggered an immediate format check followed by asynchronous verification. (L166–185)
- Calculation impact varied by ID type. For example, the table marked Canadian GST/HST and QST numbers as affecting calculation, while Canadian BN and the listed provincial PST numbers did not. Where applicable law called for reverse charge or a zero rate, Stripe Tax used the required number format regardless of the government verification result. (L164, L187–308, especially L212–217)
- The optional Tax Calculations API example supplied the ID type and value in `customer_details[tax_ids]` so Stripe Tax could determine whether reverse charge applied. Invalid format returned `tax_id_invalid`. Where the customer had to account for tax under reverse charge, the merchant had to issue an invoice stating “Tax to be paid on reverse charge basis.” instead of collecting the tax. (L310–328)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-payment-intent-tax-ids-2026-11-07|tax/payment-intent/tax-ids · 2026-11-07]]
