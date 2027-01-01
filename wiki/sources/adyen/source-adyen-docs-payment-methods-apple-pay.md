---
title: "Adyen Apple Pay overview (web, app and in-person routes)"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/apple-pay"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/apple-pay/2026-12-27.md"
  - "adyen/docs/payment-methods/apple-pay/2026-09-15.md"
tags: [adyen, apple-pay, wallets, payment-methods, certificates]
---

## Overview

Adyen’s Apple Pay overview covers a network-tokenized wallet for web, app and in-store payments. Shoppers choose a card, provide contact and shipping details, then authenticate with Face ID or Touch ID. Authentication alone does not establish authorization, capture or settlement. Adyen describes Apple Pay as PSD2 SCA-compliant for European implementations (lines 23–25).

## Key takeaways

For express checkout, configure the Apple Pay Component for Web, React Native or Flutter (lines 40–46). Processing requires an Apple Pay certificate. Web merchants may use Adyen’s certificate. Mobile merchants need their own Apple Developer account and certificate (lines 84–86). General integration routes appear at lines 88–124.

Shoppers need a supported issuer, device, browser and region, plus a card already in their wallet. Eftpos in Australia, Elo in Brazil and Interac in Canada require a local business entity. Eftpos and Interac payments are automatically captured at authorization (lines 48–82). The multiple partial captures checkmark carries an unexplained “See note” qualifier (lines 36–38).

Liability shift covers American Express, Discover, JCB, Mastercard and Visa. For Visa it applies globally on iOS 16.2 or higher and to European-issued cards on iOS 16.1 or below. Mexican cards processed through Prosa are excluded. Adyen lists China UnionPay as unsupported through Apple Pay (lines 27–34).

> [!info] Documentation changes
> On 2026-09-15, lines 40–42 directed merchants to the Web Component for express checkout. On 2026-12-27, lines 40–46 retain Web and add React Native and Flutter Component setup routes. Both captures already list React Native and Flutter as general integration options (2026-09-15 lines 98–108, 2026-12-27 lines 102–112). The added express routes establish no launch date or SDK eligibility. The multiple partial captures checkmark at 2026-09-15 lines 36–38 gains “See note” at 2026-12-27 lines 36–38. The December capture supplies no corresponding explanation, so the checkmark alone cannot establish unrestricted support. Both captures specify automatic capture at authorization for Eftpos and Interac (2026-09-15 lines 66 and 70, 2026-12-27 lines 70 and 74). The shopper flow and European SCA statement remain unchanged at lines 23–25 in both captures. Both retain 2023-05-08 modification metadata at line 11 despite the Eftpos date of 5 January 2026 in the body (2026-09-15 line 66, 2026-12-27 line 70).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] Apple Pay overview is a payment-method and integration-route page, captured 2026-09-15. It describes shopper selection of a card and contact/shipping details in the Apple Pay sheet followed by Face ID or Touch ID authentication, and routes merchants to web, iOS, React Native, Flutter, API-only, and in-person guides. Authentication and a listed integration route do not establish payment authorization, capture, settlement, or merchant enablement. The page metadata says last modified 2023-05-08, though its body includes an Eftpos date of 5 Jan 2026; the snapshot does not explain that mismatch. See [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- The overview describes Apple Pay as a network-tokenized wallet for in-app, in-store and web use. It states that a Europe implementation is PSD2 SCA-compliant; treat this as the page's dated provider claim, not a merchant-specific compliance determination. See raw lines 23–25.
- Its liability-shift statement is conditional: the named networks are American Express, Discover, JCB, Mastercard and Visa; for Visa, the page says global application at iOS 16.2+, versus cards issued in Europe at iOS 16.1 or below. It excludes Mexican-card transactions processed through Prosa. The page also says China UnionPay is not supported through Adyen Apple Pay in this snapshot. See raw lines 27–34.
- The support table marks recurring, refunds, partial/multiple refunds, separate/partial/multiple captures and chargebacks, but these are overview capability marks, not enabled merchant features or completed financial operations. Actual use depends on method, account and transaction conditions in the relevant guides. See raw lines 36–38.
- Shopper availability depends on supported issuer, device/browser and country/region, plus a card already added to the Apple Pay wallet. The network list has country-specific entries; Eftpos in Australia, Elo in Brazil and Interac in Canada additionally state local-business-entity conditions. The page says Eftpos and Interac are automatically captured at authorization, a named-network condition rather than a general Apple Pay capture rule. See raw lines 44–78.
- Processing requires an Apple Pay certificate. For a web integration, the page offers Adyen's certificate; for a mobile integration, it says the merchant needs its own Apple Developer account and certificate with extra configuration. This overview does not document live certificate creation or token-decryption responsibility. See raw lines 80–82; follow the linked certificate and channel guides for those tasks.

### Detail locators · 2026-09-15

- Shopper sheet/authentication and dated SCA statement: raw lines 23–25.
- Liability-shift conditions, Prosa exclusion and China UnionPay limitation: raw lines 27–34.
- Capability table and express Web Component navigation: raw lines 36–42.
- Compatibility and supported-network geography/entity/capture qualifications: raw lines 44–78.
- Certificate split and channel-specific guide routes: raw lines 80–120.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/apple-pay/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/apple-pay/2026-09-15|Apple Pay overview, 2026-09-15 capture]]
