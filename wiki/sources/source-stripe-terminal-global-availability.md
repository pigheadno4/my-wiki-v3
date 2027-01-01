---
title: "Stripe Terminal: Global Availability"
type: source
date_ingested: 2026-04-23
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/collect-card-payment/supported-card-brands"
raw_files:
  - "stripe-terminal-payments-collect-card-payment-supported-card-brands-2026-12-29.md"
  - "stripe-terminal-payments-collect-card-payment-supported-card-brands-2026-11-07.md"
  - "stripe-terminal-global-availability-2025.md"
tags: [stripe, terminal, in-person, point-of-sale, card-reader, global, payment-methods, tap-to-pay, regional]
---

## December 29, 2026 · Stripe Terminal global availability

Use Stripe Terminal’s country and payment method matrix to match the Terminal location and Stripe account country to a reader. The December 29, 2026 guide lists only Gibraltar as Tap to Pay only and documents Hong Kong’s China UnionPay public preview.

- Review the integration country’s regional requirements and use local currency for in-person transactions. Readers configure regional payment methods automatically. In Japan, contactless payments limited to iD or QUICPay do not work with Terminal (L59–61, L80).
- Hong Kong’s UnionPay public preview lists WisePad 3, Stripe Reader T600, Stripe Reader S710 and Tap to Pay on iPhone and Android. For the listed private-preview markets in Asia-Pacific and Europe, request access through Stripe Sales. Mono-branded UnionPay cards lack offline support (L69, L88–90).
- WisePOS E requires inserted EMV chip cards for UnionPay and JCB. Neither brand supports contactless payments on that reader (L84).

On November 7, 2026, Gibraltar and Mexico were marked Tap to Pay only. On December 29, 2026, Mexico remained in preview without that restriction, leaving only Gibraltar marked. The 24 main and 16 preview markets were unchanged (both L9–55). Hong Kong UnionPay moved from a private-preview listing with both Tap to Pay platforms to a public-preview listing that also includes WisePad 3, T600 and S710 (both L69, L88). December added Tap to Pay on Android for JCB in Canada, Australia and New Zealand and added Japan to WeChat Pay’s country list (both L74, L76).

Evidence — [[raw/stripe-terminal-payments-collect-card-payment-supported-card-brands-2026-12-29|Stripe Terminal global availability, December 29]] · December 29, 2026, L36–55 for preview markets and L63–78 for the payment method and reader matrix. L80–90 cover regional requirements, routing, chip insertion, preview access and offline limits.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · terminal/payments/collect-card-payment/supported-card-brands

The November 7, 2026 guide listed Terminal availability by country and payment method, with separate reader combinations, network routing rules and private-preview conditions for China UnionPay. The snapshot documents regional support without establishing individual account or device eligibility.

> [!warning] Contradiction
> For Mexico, the November 7, 2026 global availability guide marked MX as Tap to Pay only (L49–55). The [[source-stripe-terminal-select-reader#November 2026 · terminal/payments/setup-reader|reader selection guide]] listed the S710 and WisePad 3 in public preview there (L192–193). Physical reader eligibility remains unresolved.

- The main availability list covered 24 countries, including Japan. The 16 preview markets were BG, CY, EE, GI, HK, HR, HU, LI, LT, LV, MT, MX, PL, RO, SI and SK. Only Gibraltar and Mexico carried the Tap to Pay-only designation (L9–55).
- Readers automatically configured regional payment methods. In-person transactions required local currency. The guide listed Apple Pay, Google Pay and Samsung Pay through NFC. In Japan, contactless payments supporting only iD or QUICPay were unavailable because Terminal supported international contactless networks only (L59–61).
- The matrix classified payment methods by Terminal location and Stripe account country. Visa and Mastercard covered all supported countries and readers. American Express excluded Malaysia (L63–67).
- Discover & Diners had separate US, Canadian, EMEA and Japanese reader lists. Japan listed WisePad 3, S700, S710 and Tap to Pay on both iPhone and Android. The US and Canada included Verifone V660p, UX700, P630 and M425, while EMEA listed the first three. The complete combinations appear at L68.
- China UnionPay used Discover in the US and Canada. The combined US/Canada row listed Stripe M2, WisePad 3, WisePOS E, S700, S710 and Verifone V660p, UX700, P630 and M425 (L69, L82).
- China UnionPay was in private preview in AU, HK, MY, NZ, SG, AT, BE, CZ, DK, FI, FR, DE, IE, IT, LU, NL, NO, PL, PT, ES, SE, CH and GB. Access requests went through [Stripe Sales](https://stripe.com/contact/sales). Hong Kong listed Tap to Pay on iPhone and Android. The other private-preview markets listed WisePad 3, S700 and S710. Offline mode was unsupported for mono-branded China UnionPay cards (L69, L88–90).
- Australian eftpos and Canadian Interac listed WisePad 3, WisePOS E, S700, S710, Verifone V660p, UX700, P630 and both Tap to Pay platforms. Interac also listed M425. German girocard listed WisePad 3, S700 and S710. French Cartes Bancaires listed those three readers and both Tap to Pay platforms (L70–73).
- JCB used Discover in the US and American Express in Canada, Australia and New Zealand. L74 gives the five country-specific reader combinations, including iPhone Tap to Pay in the US and both Tap to Pay platforms in Japan. WisePOS E required an inserted EMV chip card for both JCB and China UnionPay and excluded contactless transactions for those brands (L74, L84–86).
- Maestro covered supported countries outside the US. The guide dated the end of new issuance to July 2023 and identified Debit Mastercard as the replacement for expired cards. L75–78 give the reader lists and country coverage for Maestro, WeChat Pay, Affirm and PayNow.

> [!warning] Contradiction
> The April 23, 2026 guide placed Japan in preview and marked 13 markets as Tap to Pay only. The November guide placed Japan in the main list and marked only Gibraltar and Mexico as Tap to Pay only (L9–55). Its UnionPay and girocard rows also exceeded the earlier summaries’ country and reader limits (L69, L71, L88). The April raw already included M2 and WisePad 3 for UnionPay and restricted contactless use specifically on WisePOS E. The April guide explicitly excluded Diners in Japan. November’s combined Discover & Diners row listed Japan without separately resolving Diners acceptance (L68).

## Stripe Terminal: Global Availability

Country availability and payment method support matrix for Stripe Terminal.

## Key Takeaways

### Country availability

**GA (23 countries)**: AT, AU, BE, CA, CH, CZ, DE, DK, ES, FI, FR, GB, IE, IT, LU, MY, NL, NO, NZ, PT, SE, SG, US

**Preview (15 countries)**:
- **Full Terminal**: JP, PL
- **Tap to Pay only** (asterisk countries): BG, CY, EE, GI, HR, HU, LI, LT, LV, MT, RO, SI, SK

### Payment method availability

Terminal requires **local currency** for all in-person transactions. Readers auto-configure for their region.

| Payment method | Type | Countries | Notes |
| --- | --- | --- | --- |
| Visa | Card | All Terminal countries | All reader types |
| Mastercard | Card | All Terminal countries | All reader types |
| American Express | Card | All Terminal countries except Malaysia | All reader types |
| Discover & Diners | Card | US, CA, JP (preview), EMEA | Reader varies by region; Diners not in JP |
| China Union Pay | Card | US, CA | Over Discover network; WisePOS E + S700/S710 only; no contactless |
| eftpos | Card | Australia | WisePad 3, WisePOS E, S700, S710, Tap to Pay |
| girocard | Card | Germany | WisePad 3, S700 only |
| Cartes Bancaires | Card | France | WisePad 3, S700, S710, Tap to Pay (preview) |
| Interac | Card | Canada | WisePad 3, WisePOS E, Verifone P400, S700, S710, Tap to Pay (preview) |
| JCB | Card | US, CA, AU, NZ, JP | Via Discover (US) or Amex (CA/AU/NZ) network; WisePOS E contactless not supported |
| Maestro | Card | All non-US Terminal countries | Sunsetting: no new cards issued since July 2023; replacing with Debit Mastercard |
| WeChat Pay | Wallet | 20 countries (AU, AT, BE, CA, DK, FI, FR, DE, IE, IT, LU, NL, NO, PT, SG, ES, SE, CH, GB, US) | WisePOS E, S700, S710, Tap to Pay |
| Affirm | BNPL | US, CA, GB | WisePOS E, S700, S710, Tap to Pay |
| PayNow | Real-time payments | Singapore | WisePOS E, S700, S710, Tap to Pay |

NFC mobile wallets supported across Terminal: **Apple Pay, Google Pay, Samsung Pay**

### Reader hardware referenced

- **Verifone P400** — US legacy reader
- **Stripe M2** — compact mobile reader
- **Chipper 2X BT** — Bluetooth mobile reader
- **WisePad 3** — countertop reader
- **WisePOS E** — smart reader with screen
- **Stripe Reader S700** — smart reader
- **Stripe Reader S710** — smart reader (newer)
- **Tap to Pay on iPhone / Android** — no hardware required

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-terminal-payments-collect-card-payment-supported-card-brands-2026-12-29|December 29, 2026 · Stripe Terminal global availability]]

- [[raw/stripe-terminal-payments-collect-card-payment-supported-card-brands-2026-11-07|terminal/payments/collect-card-payment/supported-card-brands · 2026-11-07]]

- [[stripe-terminal-global-availability-2025]] — verbatim country + payment method availability page
