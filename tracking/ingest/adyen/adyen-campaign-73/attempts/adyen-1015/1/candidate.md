---
title: "Adyen cardholder name validation"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cards/name-validation"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/cards/name-validation/2026-12-27.md"
  - "adyen/docs/payment-methods/cards/name-validation/2026-09-15.md"
tags: [adyen, cards, name-validation, online-payments]
---

## Overview

Adyen’s December 27 guide covers Visa and Mastercard cardholder name checks against issuer records during zero-value authorizations in the Advanced online payments flow. It requires Checkout API v69 or later, an API key with the Checkout webservice role and issuer readiness. It lists the United States, Canada, United Kingdom and Europe. Each performed validation incurs a fee (lines 21–38).

## Key takeaways

Send /payments with amount.value set to 0 and paymentValidations.name.status set to requested. For cards, use paymentMethod.type scheme and encrypted card fields unless fully PCI compliant. Adyen recommends shopperName.firstName and shopperName.lastName. If shopperName is absent, Adyen derives the first name from paymentMethod.holderName up to the first space or period. For Apple Pay and Google Pay, the merchant must pass the name entered at checkout because these wallets do not return it (lines 64–73, 720–724).

Read paymentValidations.name.status in the synchronous response for performed, notPerformed or notSupported. Issuer non-support carries no validation fee. Check result for match, partialMatch or noMatch. Visa supplies individual and full-name outcomes plus raw status. Mastercard supplies only the full-name outcome and no raw status. The merchant decides whether to authorize a payment separately or seek further verification (lines 51–56, 733–759).

> [!warning] Contradiction
> Conflict in the Visa test examples persists. Both 2026-09-15 (lines 525–529, 623) and 2026-12-27 (lines 755–759, 853) map raw fullName 01 to match in the outcome table but pair it with partialMatch for John Peter Smith. That example cannot establish a reliable mapping. The 2026-09-15 requirements listed the United States, United Kingdom and Europe (lines 33–36). The 2026-12-27 requirements add Canada while retaining the issuer, scheme, zero-value, Advanced flow, API version and credential conditions (lines 35–38). The captures establish no launch date or universal issuer coverage. On 2026-09-15, Java, PHP, C#, Go and TypeScript examples omitted paymentValidations (lines 142–151, 193–205, 249–260, 345–356, 477–487). On 2026-12-27, all five Latest version examples include it (lines 137–165, 193–227, 268–308, 394–428, 535–569). Earlier versions still omit it in PHP v28.3.0–v29.0.0 and .NET v32.2.1–v33.0.0 (lines 615–662, 668–717). Both guides explicitly require the request flag and merchant handling of checkout-entered names for Apple Pay and Google Pay (2026-09-15 lines 69–71, 2026-12-27 lines 71–73).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide (last-modified metadata 2022-08-09; captured 2026-09-15) describes requesting a Visa or Mastercard cardholder-name comparison against issuer records during a **zero-value authorization** in the **Advanced online-payments flow**, Checkout API **v69 or later**. It presents fraud, KYC and payout reliability as potential uses, not proof of identity, regulatory compliance, a paid authorization, capture, settlement, or payout. A fee applies to each transaction where name validation is performed. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- The stated requirements are an API key on a credential with the Checkout webservice role, issuer readiness, a zero-value authorization, and Visa or Mastercard payments in the United States, United Kingdom, or Europe. This dated scope does not establish current issuer or merchant eligibility. (raw lines 27–36)
- Send `/payments` with `amount.value: 0`, card details (`paymentMethod.type: scheme`), the cardholder name, and `paymentValidations.name.status: requested`. The guide specifies encrypted card fields, with unencrypted fields only for a fully PCI-compliant integration. `shopperName.firstName` and `lastName` are preferred; if omitted, Adyen falls back to `paymentMethod.holderName`, deriving the first name up to its first space or period. Apple Pay and Google Pay do not return the shopper name for this flow; the merchant must collect a checkout-entered name and pass it to `/payments`. (raw lines 47–54, 60–71, 490–494)
- The synchronous response's `paymentValidations.name.status` can be `performed`, `notPerformed`, or `notSupported`. The guide says unsupported issuer validation has no validation charge. Visa returns a raw status; Mastercard does not. A separate `result` supplies `match`, `partialMatch`, or `noMatch`; Visa has full/first/middle/last-name fields, Mastercard full name only. The schemes maintain the full-name combination logic, which Adyen says is opaque to it. A merchant must decide what to do with the result, for example separately authorize a payment or seek additional verification. (raw lines 49–56, 503–529)
- Example response `resultCode: Authorised` is paired with `amount.value: 0`; it illustrates the zero-value check, not movement of purchase or payout funds. Test names and the `NotPerformed`/`NotSupported` reference triggers are test fixtures, not live controls. (raw lines 537–590, 592–653)

### Example qualifications and conflicts · 2026-09-15

- The curl, Node, Python and Ruby examples include `paymentValidations.name.status: requested`; the Java, PHP, C#, Go and TypeScript request snippets omit `paymentValidations` even though the prose says to include it. Those snippets alone are incomplete for requesting validation. (raw lines 49, 69, 79–108, 142–151, 193–205, 249–260, 278–306, 345–356, 371–399, 413–440, 477–487)
- The Visa test row for “John Peter Smith” shows raw `fullName: 01` together with Adyen `fullName: partialMatch`, while the outcome mapping labels Visa raw `01` as `match`. Treat that row as an unresolved example inconsistency, not a dependable mapping rule. (raw lines 525–529, 618–624)
- The guide says additional `paymentValidations` types are being developed; this is future-facing guidance, not evidence that those types are supported in this snapshot. (raw line 56)

### Detail locators · 2026-09-15

- Requirements and flow: raw lines 27–56.
- Request fields, wallet-name handling and language examples: raw lines 60–489.
- Holder-name fallback and response status/outcomes: raw lines 490–529.
- Illustrative responses and test scenarios: raw lines 531–653.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/cards/name-validation/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/cards/name-validation/2026-09-15|Adyen name validation guide, 2026-09-15 snapshot]]
