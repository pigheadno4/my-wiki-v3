---
title: "Adyen Google Pay API-only integration"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/google-pay/api-only"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/google-pay/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/google-pay/api-only/2026-09-15.md"
tags: [adyen, google-pay, wallet, api-only, online-payments]
---

## Overview

The 2026-12-27 guide covers adding Google Pay to an existing API-only checkout on Web or Android. Merchants need Checkout API v67 or later and prior Google Pay setup. Offer Google Pay in supported markets. Selecting it opens the payment sheet. Discovery through /paymentMethods is optional (lines 17–42).

## Key takeaways

The merchant server sends the Google Pay PaymentData token to /payments as paymentMethod.googlePayToken with paymentMethod.type set to googlepay. Supply browserInfo to trigger 3D Secure and returnUrl for the shopper’s return (lines 44–54, 399–413). The guide names redirect and threeDS2 actions but illustrates only a redirect. Present the eventual /payments or /payments/details resultCode (lines 923–970).

Returning shoppers confirm each wallet payment on their device. Do not use an Adyen-stored token for Google Pay one-click checkout despite occasional approvals. Merchants may use shopper tokens for subscriptions and unscheduled card-on-file payments they initiate (lines 972–981).

Test-suite DPAN cases require native Android or Chrome on Android. Without the suite, 3DS2 testing requires American Express or Discover (lines 985–1005).

Before going live, verify the API credential’s API Clientside Encryption Payments role, associate the Google Merchant ID with the Adyen merchant account and complete Google’s production steps. Website merchants must add every button domain themselves in the Google Pay & Wallet Console. Shoppers must be signed into Google with a valid Google Pay payment method (lines 1009–1028).

> [!info] Documentation changes
> On 2026-09-15, the guide described creating a shopper token for subsequent recurring payments without distinguishing one-click checkout (lines 531–534). On 2026-12-27, it explicitly prohibits using an Adyen-stored token for returning shoppers’ Google Pay one-click payments and permits tokens for merchant-initiated subscriptions and unscheduled card-on-file payments. A stored-token request lacks the payment-specific wallet cryptogram. Some issuers and schemes authorize such requests despite the usual refusal, but the guide advises against relying on that exception (lines 972–981).
>
> The 2026-09-15 live checklist covered the API credential role, Google Merchant ID association, Google production deployment and shopper prerequisites (lines 562–577). The 2026-12-27 checklist retains them and adds a website-specific requirement for merchants to register every domain displaying the Google Pay button in the Google Pay & Wallet Console. Adyen does not register those domains. Live Google Pay works only on added domains (lines 1009–1028).
>
> The 2026-09-15 requirements explicitly covered Customer Area setup, PAYMENT_GATEWAY tokenization, adyen as gateway and the merchant or company account name as gatewayMerchantId (lines 21–43). The 2026-12-27 requirements link to separate Google Pay setup instructions and retain Checkout API v67 or later (lines 23–28). The omission does not establish that gateway setup was withdrawn. Optional discovery, server token submission, conditional 3DS handling, shopper-facing results and testing restrictions remain consistent (2026-09-15 lines 45–69, 482–529, 536–560 and 2026-12-27 lines 30–54, 923–970, 983–1007).
>
> December separates latest and earlier SDK examples (2026-12-27 lines 56–508, 510–921) where September showed one set (2026-09-15 lines 71–480). The newer Go example uses v21 imports (2026-12-27 lines 327–336). The earlier example retains September’s v10.4.0 label with v9 imports (2026-09-15 lines 303–312 and 2026-12-27 lines 744–753). Both December curl examples still show TEST v68 and annotated field names (lines 58–87, 512–541). These examples do not change the stated Checkout API minimum.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide (last-modified metadata 2023-05-31; captured 2026-09-15) adds Google Pay to an **existing API-only checkout integration** for a merchant-built payment form. It describes Google Pay API token collection on Web or Android and an Adyen Checkout server `/payments` request. Its specified tokenization method is **PAYMENT_GATEWAY** with Adyen as gateway; it does not provide a merchant-decryption flow, merchant key instructions or a PCI-level determination. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- The stated prerequisites are adding Google Pay in Customer Area, **Checkout API v67 or later**, and integrating Google's Web or Android Pay API with `gateway: adyen` and `gatewayMerchantId` set to the merchant or company account name. Google API setup remains a separate responsibility. (raw lines 21–43)
- Show the method where Google Pay is supported. An optional `/paymentMethods` discovery request uses supported `countryCode`, `amount.currency`, and `channel: Web` or `Android`; `NL`/`EUR` are examples. A response may identify `paymentMethod.type: googlepay`; this and a displayed payment sheet do not establish a payment result or universal region/currency support. (raw lines 45–57)
- Obtain `PaymentData.token` from Google Pay and send it **from the merchant server** as `paymentMethod.type: googlepay` and `googlePayToken` in Adyen `/payments`. The guide calls for `browserInfo` if triggering 3D Secure and a `returnUrl` for a post-3DS redirect. It does not instruct the merchant to decrypt the Google token or handle Google private keys on this gateway path. (raw lines 59–69)
- A payment response can carry `Authorised` or an `action` requiring further 3DS authentication; the text names `redirect` and `threeDS2` action types. The example `RedirectShopper` response and the linked redirect guide are authentication continuation, not final authorization, capture or settlement proof. Present the eventual `/payments` or `/payments/details` result code; the table distinguishes `Authorised`, `Error` with `refusalReason`, and bank `Refused`. (raw lines 482–529)
- For recurring, the page points to creating a shopper token first and making later token payments; it does not spell out consent or recurring request contracts. TEST setup uses a Google account/wallet and either Google's test-card suite or real wallet cards mapped to Adyen test cards. The stated test-suite DPAN cases are native Android/Chrome on Android only; without the suite, Amex or Discover is specified for 3DS2 tests. These are TEST examples, not live payment proof. (raw lines 531–560)
- Before LIVE, the guide lists the **API Clientside Encryption Payments role**, associating the Google Merchant ID with the Adyen merchant account, and Google's Web/Android production-deploy steps. It says production availability also depends on a shopper logged into Google with a valid payment method. This is a dated checklist, not proof of actual merchant enablement, PCI compliance or successful processing. (raw lines 562–577)

### Example qualifications · 2026-09-15

- The curl example shows a TEST v68 endpoint and rendered `{hint:...}` placeholders inside JSON field names; those annotations are not a literal executable request. Language-library versions vary, and the Go snippet labels library v10.4.0 while importing `/v9/` paths. Verify examples against the selected SDK/API version rather than treating them as a full production implementation. (raw lines 71–100, 102–479, especially 306–312)
- The page says a 3DS response may contain `redirect` **or** `threeDS2`, while its next numbered step broadly says to redirect on any `action`. Follow the action type and linked flow rather than assuming every action is a URL redirect. (raw lines 493–518)

### Detail locators · 2026-09-15

- Prerequisites, Google gateway specification, discovery and channel: raw lines 21–57.
- Server payment handoff and versioned examples: raw lines 59–480.
- Results and 3DS continuation: raw lines 482–529.
- Recurring, TEST and LIVE conditions: raw lines 531–577.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[adyen-tokenization]]
- [[adyen-3d-secure]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/google-pay/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/google-pay/api-only/2026-09-15|Adyen Google Pay API-only guide, 2026-09-15 snapshot]]
