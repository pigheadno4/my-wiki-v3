---
title: "Adyen Docs: MobilePay"
type: source
date_ingested: 2026-10-26
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/mobilepay"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/mobilepay/2026-12-27.md"
  - "adyen/docs/payment-methods/mobilepay/2026-09-15.md"
tags: [adyen, mobilepay, wallets, online-payments, payouts]
---

## Overview

The 2026-12-27 guide covers MobilePay online wallet payments in Denmark and Finland in DKK and EUR. Adyen announces a change to the Vipps name and logo on 12 January 2027, with integration, pricing, settlement and shopper experience unchanged. Adyen will update Drop-in and Components unless the merchant uses a custom name or logo. Merchants using API-only or custom branding should prepare both assets and start using them on 12 January 2027, no earlier (lines 17–19, 25–33).

## Key takeaways

Shoppers need the app and a linked Visa, Mastercard or Dankort. In-app checkout switches to MobilePay for authentication. Website checkout first collects the phone number on a MobilePay-hosted page, then prompts the shopper by push notification to open the app. The matrix marks recurring payments unsupported and lists refund, capture and chargeback capabilities (lines 27–33).

Experimental payouts to linked Visa or Mastercard cards require Adyen approval, a balance platform and the Transfers API. The deprecated Payout API cannot be used. Configure recurring lifecycle webhooks and set enablePayOut to true in a MobilePay /payments request. Only /payments supports token creation. Use the webhook token solely for payouts in /transfers at counterparty.card.cardIdentification. After successful payout, MobilePay receives only the balance transfer ID as reference (lines 35–67).

> [!info] Documentation changes
> The 2026-09-15 introduction contained no rebranding notice (lines 17–27). On 2026-12-27, Adyen announced the Vipps name and logo for Denmark and Finland for 12 January 2027. Adyen will update Drop-in and Components unless a custom name or logo is used. API-only and custom-branding merchants should prepare the assets and use them on that date, no earlier. Adyen expects integration, pricing, settlement and shopper experience to remain unchanged (line 19). The announcement does not confirm rollout.
>
> The 2026-09-15 guide required merchants using both Visa/Mastercard payouts and MobilePay payouts to create separate merchant accounts for each type’s associated token-generating pay-ins (line 64). The 2026-12-27 limitations omit that instruction (lines 60–67). The omission does not establish that one account can serve both types. Shopper authentication, the capability matrix and the experimental payout flow otherwise remain unchanged (2026-09-15 lines 23–63, 65–66 and 2026-12-27 lines 25–67). The earlier capture already called the Payout API deprecated and incompatible with MobilePay payouts (2026-09-15 line 41 and 2026-12-27 line 43).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Docs overview describes MobilePay acceptance in online payments and links to channel-specific integration guides. It describes a DK/FI wallet redirect flow in DKK/EUR, with a separate, experimental route for payouts to linked cards. It is a captured guide, not evidence of present merchant enablement or payment execution. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- Shoppers need the MobilePay app and at least one linked Visa, Mastercard, or Dankort card. An in-app payment switches to MobilePay for shopper authentication; a website payment first redirects to a MobilePay-hosted phone-number page, then sends a device notification to open the app for authentication. This describes shopper authentication, not a final authorization or settlement result. See raw lines 23–27.
- The overview's dated capability matrix labels MobilePay a redirect wallet for DK/FI and DKK/EUR. It marks recurring with an X, while marking refunds, partial and multiple partial refunds, separate and partial captures, multiple partial captures, and chargebacks with checkmarks. These are overview capability marks, not merchant-specific eligibility or successful lifecycle outcomes. See raw lines 29–31.
- The distinct payout route requires Adyen approval and a balance platform with Transfers API; the deprecated Payout API does not work for this feature. A MobilePay `/payments` request with `enablePayOut: true` creates a payout-only token delivered in a recurring lifecycle webhook. That token cannot be used for recurring or card-on-file payments. See raw lines 33–56.
- Adyen calls MobilePay payouts experimental. The snapshot limits them to Visa/Mastercard cards, requires separate merchant accounts when using both Visa/Mastercard payouts and MobilePay payouts to collect their associated pay-ins, and supports token creation only through `/payments`. After payout completion, MobilePay receives only the balance transfer ID as transaction reference. See raw lines 58–66. The payout-token lifecycle wording does not override the checkout matrix's recurring X.

### Detail locators · 2026-09-15

- Payout approval, platform, lifecycle webhook names, `enablePayOut`, token use, and `/transfers` counterparty parameter: raw lines 33–56.
- Web, iOS, Android, React Native, Flutter, API-only and Pay by Link navigation: raw lines 68–110. The child guides carry channel-specific implementation details.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[adyen-payouts]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/mobilepay/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/mobilepay/2026-09-15|MobilePay overview, fetched 2026-09-15]]
