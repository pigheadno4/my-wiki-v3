---
title: "In-person payment methods | Adyen Docs"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/what-we-support/payment-methods"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/what-we-support/payment-methods/2026-12-27.md"
  - "adyen/docs/point-of-sale/what-we-support/payment-methods/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-api, payment-methods, cards, wallets]
---

## Overview

Adyen’s 2026-12-27 guide lists in-person payment methods for Terminal API integrations by market, refund type and chargeback support. Standalone terminals have a separate card and wallet statement. Mobile solutions support only a subset of the listed methods. The tables do not establish merchant enablement or currency acceptance (lines 19–36, 42–69, 231–234).

## Key takeaways

Adding Diners or Discover includes the other in setup. Only some US-issued Visa and Mastercard cards qualify for FSA/HSA payments. Brazil and Mexico require referenced refunds where refunds are supported. Integrations must handle girocard offline EMV even without account enablement (lines 71–77).

Manual entry is a fallback after chip, NFC and swipe fail. Six schemes decline both swipe and manual entry (lines 85–94). Offline and manually keyed transactions leave the merchant liable for fraud chargebacks (lines 215–229).

For NFC wallets, the merchant initiates payment and the shopper presents and verifies on their device. The terminal displays approval on success (lines 112–125). QR flow restrictions and GrabPay and IRIS exceptions appear at lines 142–176.

Digit-based payments require shopper approval in the app after terminal entry (lines 180–190). Gift cards and meal vouchers generally support balance inquiries, but the specified local gift cards support payments only (lines 192–207).

> [!info] Documentation changes
> On 2026-09-15, Accel, NYCE, PULSE and STAR showed an X for unreferenced refunds. On 2026-12-27, they say “not recommended,” matching Maestro USA on both dates (both captures, lines 44, 61, 64–66). This change in guidance does not establish successful processing. September described a possible offline US Debit response variant of uspindebit (line 77). December identifies the domestic networks and points to Intelligent Payment Routing (line 81). The omission does not establish that the variant was retired. December adds automatic joint setup for Diners and Discover and limited US-issued Visa and Mastercard FSA/HSA eligibility (September lines 52–53, 62, 67, 71–73 and December lines 71–77).
>
> September described BLIK code entry in Poland to authorize payment (lines 174–184). December adds MB WAY phone entry in Portugal and explicitly places shopper app approval after terminal entry for both methods (lines 180–190). December also adds European meal vouchers and explicitly covers meal-voucher balance inquiries, retaining Brazil’s PAT vouchers and the payments-only restriction for specified local gift cards (September lines 186–200 and December lines 192–207).
>
> The 2026-10-13 wiki summary understated the IRIS eligibility restriction by saying only that onboarding with a Greek bank was required. Both captures require a Greek bank that supports IRIS, with Adyen acting only as gateway. The merchant must handle IRIS refunds and cancellations through its acquirer bank. GrabPay still requires a reference and allows only full refunds (2026-09-15 lines 149–150, 167–172 and 2026-12-27 lines 153–154, 171–176).

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen webpage snapshot lists payment-method families presented for point-of-sale integrations using Adyen Terminal API and Adyen-supplied payment terminals. Its tables distinguish card schemes, NFC and QR wallets, one-time numeric codes, and gift or prepaid cards by listed countries/regions, referenced and unreferenced refunds, and chargebacks. These historical listings are retrieval evidence, not proof of current merchant enablement, terminal/model support, currency acceptance, a live transaction result, or the behavior of a versioned SDK.

### Key takeaways · 2026-09-15

- The page is scoped to a Terminal API integration. It separately notes that Standalone terminals accept cards and wallet methods. Its card table includes global and local credit/debit schemes and US debit networks; the tables must be read per method and country/region rather than treating all listed methods as available for every merchant or terminal.
- Card entry includes chip, NFC contactless and magnetic swipe, with manual entry after those fail. The page warns that Bancontact, BankAxept, Cartes Bancaires, Dankort, girocard, and Interac decline transactions obtained by swipe or manual entry. US debit offline routing can return the `uspindebit` variant when the terminal does not yet know the eventual debit network. Co-badged card application selection is a separate routing concern.
- NFC wallets listed are Apple Pay, Google Pay and Samsung Pay on Adyen-supplied terminals; their payment flow is described as card-like with device presentation and verification. Wallet passes are a distinct feature, with Apple Wallet passes listed in this snapshot. QR wallets use merchant-presented or shopper-presented QR exchange, but several listed methods support only merchant-presented flow. The per-method QR table has materially different refund and chargeback entries.
- The page imposes method and region qualifications: unreferenced refunds are unavailable in Brazil and Mexico; GrabPay is limited to full referenced refunds; IRIS refunds and cancellations go through the acquirer bank rather than Adyen, and IRIS requires onboarding with a Greek bank while Adyen serves as gateway. BLIK is the one-time numeric-code method listed for Poland. Gift-card providers and local gift-card operations vary.
- The source's chargeback discussion distinguishes secure card-entry/verification combinations from offline or manually keyed transactions, which it describes as lacking fraud-chargeback liability shift. The Mobile solutions section explicitly says those solutions do not support every method listed here and redirects readers to their own supported-method status. No currency matrix appears on this page; do not infer currency support from a country/region cell.

### Detail locators · 2026-09-15

- `Credit and debit cards` — card-scheme and US debit table with payment type, refund/chargeback indicators and countries/regions; Brazil/Mexico refund restriction and girocard offline note.
- `Debit cards in the US`, `Card entry methods`, `Cardholder verification`, and `Co-badged cards` — network routing, entry restrictions, CVM, and application selection.
- `NFC wallets` and `Wallet passes` — listed wallet services, card-like terminal flow, and Apple Wallet pass scope.
- `QR code wallets` > `Supported flows`, `Refunds`, `Local onboarding` — method/region table, merchant-presented-only methods, GrabPay and IRIS exceptions, Greek-bank onboarding.
- `One-time numeric code` and `Prepaid and gift cards` — BLIK and stored-value provider tables, including limits on local gift-card operations.
- `Chargeback risk`, `Payment methods in Mobile solutions`, and `Next steps` — risk qualifications, mobile-solution limitation, and separate request/manage-payment-method navigation.

### Related · 2026-09-15

- Company: [[adyen]]
- Concept: [[adyen-terminal-api]]
- Related variant reference: [[adyen-payment-method-variants]] (transaction labels and Management API adding-method indicators have different scope)

## Raw Sources

- [[raw/adyen/docs/point-of-sale/what-we-support/payment-methods/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/what-we-support/payment-methods/2026-09-15|2026-09-15 Adyen POS payment-method snapshot]]
