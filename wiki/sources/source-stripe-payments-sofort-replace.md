---
title: "Stripe — Remove and replace SOFORT in your integration"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/sofort/replace"
raw_files:
  - "stripe-payments-sofort-replace-2026-11-07.md"
tags: [stripe, bank-redirects]
---

## Overview

The November 7, 2026 guide documented the March 31, 2025 discontinuation of standalone SOFORT and the changes required to avoid payment failures across payment, subscription and Connect integrations. It explained how existing SEPA Direct Debit mandates were affected and compared replacement methods, recommending Klarna’s pay-in-full bank transfer option.

## Key takeaways and detail locators

- Stripe automatically hid SOFORT in Checkout, Payment Element, Invoicing and Payment Links when dynamic payment methods were enabled. For explicit configurations, the guide instructed businesses to remove `sofort` from PaymentIntent or Checkout Session payment method types, invoice `payment_settings.payment_method_types` or Sources types as applicable. Payment Element integrations also had to stop selecting it at confirmation, and direct API integrations had to remove it from checkout options. (L20–31)
- Future-payment and subscription integrations also required updates, including removing `sofort` from SetupIntent creation for future off-session payments in Payment Element and direct API integrations. Existing SEPA Direct Debit mandates initiated through SOFORT remained active. (L33–47)
- Platforms, connectors and Stripe apps had to update payments and onboarding. For new connected accounts, the guide directed platforms to set SOFORT to **Off by default** to block renewed requests for `sofort_payments` and to update user-facing documentation and dashboards. (L49–55)
- Refunds continued after discontinuation for up to 180 days from the original SOFORT payment. SOFORT did not support disputes. SEPA Direct Debit payments followed their own dispute process. (L57–63)
- Klarna’s pay-in-full option, previously called Pay Now, used SOFORT for bank transfers and was the closest replacement flow. The guide listed Klarna recurring payments as a private preview requiring an access request. It described Pay by Bank as supported in the UK and reported early interest collection for expansion to Germany. (L14, L67–73, L79–83, L92–102)
- The comparison listed standard SEPA Direct Debit payout timing at 35,000 USD in SEPA Direct Debit volume and five business days below that threshold. SEPA disputes were automatically honored up to eight weeks after the account debit. The bank transfer refund and partial-refund entry excluded international wires. (L84–90)

## Related

- [[stripe]]
- [[stripe-bank-redirects]]

## Raw Sources

- [[raw/stripe-payments-sofort-replace-2026-11-07|payments/sofort/replace · 2026-11-07]]
