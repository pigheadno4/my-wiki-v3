---
title: "MoMo wallet overview"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/momo-wallet"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/momo-wallet/2026-12-27.md"
  - "adyen/docs/payment-methods/momo-wallet/2026-09-15.md"
tags: [adyen, momo, wallet, vietnam, online-payments]
---

## Overview

Adyen’s 2026-12-27 overview describes MoMo as a redirect wallet for online payments in Vietnam (VN) in Vietnamese dong (VND). Users register with a mobile number and can fund their wallet from a linked bank account or credit card or deposit cash at MoMo stores (lines 17–23, 50–52).

## Key takeaways

On desktop web, shoppers select MoMo, scan the QR code on MoMo’s website with the MoMo app and confirm payment. On mobile web, they can use the app or log in on MoMo’s mobile page with their phone number and password. Both routes return shoppers to the merchant website (2026-12-27, lines 29–40).

In a merchant app, selecting MoMo redirects shoppers to the MoMo app for one-time password authentication, then back to the merchant app. Return alone does not establish authorization, capture or settlement (2026-12-27, lines 42–48).

The matrix marks recurring payments, refunds, partial refunds and multiple partial refunds as supported. It marks separate, partial and multiple partial captures and chargebacks as unsupported (2026-12-27, lines 50–52).

The guide lists pre-built UI options for Web, iOS, Android, React Native and Flutter, an API-only option for a custom website, iOS or Android UI, and Pay by Link (2026-12-27, lines 54–96).

> [!info] Documentation changes
> The 2026-09-15 overview linked to In-person payments after Pay by Link (lines 92–102). On 2026-12-27, Pay by Link is the last integration option before See also (lines 92–103). The omission leaves this overview without a point-of-sale route and does not establish that Adyen withdrew in-person MoMo support. Both captures retain the same shopper journeys and VN/VND capability marks (2026-09-15 and 2026-12-27, lines 25–52) and the same online integration choices (both dates, lines 54–96). The Payment methods entry remains a navigation link (2026-09-15, line 109 and 2026-12-27, line 103).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen overview describes **MoMo**, a Vietnam e-wallet, for online payments. It outlines different desktop-web, mobile-web and mobile-app shopper journeys, gives a historical method-capability matrix, and routes to channel-specific integration guides. It is not a merchant-onboarding or completed-payment record. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Scope:** the page describes MoMo users registering by mobile number and funding wallets through linked bank accounts/cards or offline deposits. Its matrix classifies the method as a **redirect wallet** for **VN/VND**. The page's user-count and market-share statements are dated snapshot claims, not current measurements or merchant eligibility. (raw lines 17–23, 50–52)
- **Shopper journeys:** on desktop web, shoppers are described as going to MoMo's website, scanning a QR code with the MoMo app and confirming, then returning to the merchant site. On mobile web, they go to MoMo's mobile page and choose the app or a phone-number/password login before returning. In a mobile app, they go to the MoMo app, provide a one-time password to authenticate, then return to the merchant app. Redirect, scan, authentication and return are journey steps; the page does not report a final authorization, capture or settlement result. (raw lines 25–48)
- **Capability marks:** the VN/VND row marks **recurring, refunds, partial refunds and multiple partial refunds** with checkmarks. It marks **separate, partial and multiple partial captures, and chargebacks** with x symbols. These are the page's historical capability labels, not a token/mandate creation procedure, live-account entitlement, executed refund, or transaction-state guarantee. (raw lines 50–52)
- **Navigation:** the page links Web, iOS, Android, React Native, Flutter and API-only guides; the API-only label says merchants build their own UI for website or native apps. Pay by Link and in-person payments are separately linked routes, not details of the online redirect flow. The overview gives no endpoint, SDK/version, TEST/LIVE, credential or merchant-enablement steps; the child guides own those specifics. (raw lines 54–102)

### Detail locators · 2026-09-15

- Wallet description and claimed reach: raw lines 17–23.
- Desktop, mobile-web and native-app shopper descriptions: raw lines 25–48.
- VN/VND capability matrix, including refund and capture marks: raw lines 50–52.
- Channel, API-only, Pay by Link and POS navigation: raw lines 54–102.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-momo-wallet-web]]
- [[source-adyen-docs-payment-methods-momo-wallet-api-only]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/momo-wallet/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/momo-wallet/2026-09-15|Adyen MoMo wallet overview, 2026-09-15 snapshot]]
