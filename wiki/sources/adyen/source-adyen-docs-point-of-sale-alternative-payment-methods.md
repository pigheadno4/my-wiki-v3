---
title: "Adyen Docs: Alternative payment methods at point of sale"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/alternative-payment-methods"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/point-of-sale/alternative-payment-methods/2026-12-27.md"
  - "adyen/docs/point-of-sale/alternative-payment-methods/2026-09-15.md"
tags: [adyen, point-of-sale, alternative-payment-methods, gift-cards, qr-wallets]
---

## Overview

Adyen’s 2026-12-27 point-of-sale overview describes gift cards, digit-based payments and QR code wallets for in-person payments. Its implementation directory also links to meal or food vouchers in Brazil and FSA/HSA payments in the US (lines 19–31 and 33–53).

## Key takeaways

Gift cards hold prepaid monetary value. Whether they can be reloaded, cashed out or disabled depends on the provider (lines 23–24).

For digit-based payments, the shopper enters a one-time code or their phone number on the payment terminal to authorize the payment (lines 26–27).

For QR wallet payments, the shopper uses a phone wallet app linked to a credit or debit card. The terminal and app communicate through a QR code (lines 29–31).

The implementation links identify method-specific guides. The overview does not establish merchant or shopper eligibility, which digit-based inputs a particular method accepts, or how to confirm payment success (lines 23–53).

> [!info] Documentation changes
> On 2026-09-15, the guide described the shopper generating a unique, single-use numeric code with a bank or payment app and entering it on the terminal (lines 26–27 and 43–45). The earlier wiki’s code-only description accurately reflected that capture but would be too narrow for the 2026-12-27 guide. Under the broader digit-based label, the shopper enters a one-time code or their phone number on the terminal to authorize payment. The guide no longer specifies how the code is generated, and the destination path is unchanged (lines 26–27 and 43–45). The implementation directory adds a US FSA/HSA link (2026-09-15 lines 33–49, 2026-12-27 lines 33–53). Gift-card provider conditions, QR wallet communication and Brazil voucher navigation remain unchanged (both captures, lines 23–24, 29–31 and 35–37). The new wording does not establish that every digit-based method accepts both inputs or that app-generated codes ceased to work.

## Related

- [[adyen]] · [[adyen-pos-alternative-payment-methods]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen point-of-sale documentation hub introduces alternatives to traditional card payments in an in-person terminal context. Its main routes are gift card payments, one-time numeric code payments, and QR code wallet payments; it also links to Brazil meal or food vouchers. The 2026-09-15 snapshot is a navigation overview, not a current payment-method availability, merchant eligibility, integration-detail, or successful-payment claim. [[adyen]] [[adyen-pos-alternative-payment-methods]]

### Key takeaways · 2026-09-15

- Gift cards are described as prepaid cards with stored monetary value. Whether a card can be loaded, cashed out, or disabled depends on its provider; the hub does not supply provider-specific rules. See pinned raw lines 23–24.
- For the one-time numeric code route, the shopper generates a unique single-use code with a bank or payment app and enters it on the payment terminal to authorize a transaction. See pinned raw lines 26–27.
- For the QR wallet route, the shopper uses a phone wallet app for an in-person payment, with the terminal and app communicating through a QR code. The overview says the app is linked to a credit or debit card (bank account); it does not specify the individual wallet or funding rules. See pinned raw lines 29–31.
- Brazil meal or food vouchers appear as a separate linked implementation route. This hub supplies no voucher transaction or eligibility detail. See pinned raw lines 33–37.

### Detail locators · 2026-09-15

- **Alternative payment methods** (pinned raw lines 15–31) — scope and descriptions of gift cards, one-time numeric codes, and QR code wallets.
- **What alternative payment methods do you want to implement?** (pinned raw lines 33–49) — child-guide navigation, including Brazil meal vouchers.

### Related · 2026-09-15

- [[adyen-pos-alternative-payment-methods]] — POS-specific method-family hub.
- [[adyen-terminal-api]] — broader terminal-message architecture; method-specific behavior belongs to the linked guides.

### Related raw API references · 2026-09-15

The following are navigation targets in the pinned overview, not evidence read for this entry:

- Gift card payments — https://docs.adyen.com/point-of-sale/alternative-payment-methods/gift-cards-terminal-api/
- One-time numeric code payments — https://docs.adyen.com/point-of-sale/alternative-payment-methods/otc-digit-based-payments
- QR code wallet payments — https://docs.adyen.com/point-of-sale/alternative-payment-methods/qr-code-wallets
- Brazil meal vouchers — https://docs.adyen.com/point-of-sale/alternative-payment-methods/brazil-vouchers/

## Raw Sources

- [[raw/adyen/docs/point-of-sale/alternative-payment-methods/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/alternative-payment-methods/2026-09-15|Adyen POS alternative payment methods overview, fetched 2026-09-15]]
