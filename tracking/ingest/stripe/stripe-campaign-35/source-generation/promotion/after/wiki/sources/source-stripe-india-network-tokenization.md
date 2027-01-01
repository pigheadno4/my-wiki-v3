---
title: "November 2026 Stripe India network tokenization"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/india-network-tokenization"
raw_files:
  - "stripe-india-network-tokenization-2026-11-07.md"
tags: [stripe, india, cards, tokenization]
---

## November 2026 Stripe India network tokenization

The November 7, 2026 guide describes RBI card-on-file requirements for domestic transactions by domestic India businesses. It says businesses, payment aggregators, payment gateways and acquiring banks cannot store raw customer card information, and describes network or issuer tokenization. Stripe uses network tokens to save India-issued cards for future use in this scope. The guide excludes international Stripe businesses from these requirements and says cards will not be automatically tokenized (raw lines 5–26).

### Scope, consent and deregistration

The guide scopes each token to the merchant, customer card and token requestor, requires explicit user consent and an additional authentication factor before generating it, and requires the merchant to let customers deregister it. It limits merchant visibility during a transaction to last four digits, issuer name and card network. Customers see only the last four of their tokenized saved cards (raw lines 17–26 and 44).

Stripe Managed Customer Consent is the default and prompts for consent before 3D Secure for new and saved-card consent flows. Merchants can opt out in [Card Storage Consent](https://dashboard.stripe.com/settings/card_storage_consent), collect consent in their own checkout and save to the `Customer` object only when the cardholder consents (raw lines 28–44).

### If a customer declines tokenization

The guide calls for re-entering the card number, expiration and CVC for each transaction. A direct API checkout that did not collect CVC must add it and populate [the PaymentMethod card CVC field](https://docs.stripe.com/api/payment_methods/create.md#create_payment_method-card-cvc). The capture leaves the technical mechanism for deregistration open (raw lines 21–24 and 46–56).

## Related Pages

- [[stripe]] and [[stripe-index#Sources|Stripe sources]]
- [[source-stripe-cards#Authentication and Regional Notes|Card authentication and regional notes]]
- [RBI directive referenced by Stripe](https://rbi.org.in/Scripts/NotificationUser.aspx?Id=11822&Mode=0) and [Stripe Support on saving cards in India](https://support.stripe.com/questions/guide-for-saving-cards-in-india)

## Raw Sources

- [[raw/stripe-india-network-tokenization-2026-11-07|November 2026 India card-on-file tokenization guide]]
