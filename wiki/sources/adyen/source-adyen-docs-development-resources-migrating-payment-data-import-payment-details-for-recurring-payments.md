---
title: "Adyen Import Payment Details for Recurring Payments"
type: source
date_ingested: 2026-10-12
original_format: webpage
canonical_url: "https://docs.adyen.com/development-resources/migrating-payment-data/import-payment-details-for-recurring-payments"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/development-resources/migrating-payment-data/import-payment-details-for-recurring-payments/2026-12-27.md"
  - "adyen/docs/development-resources/migrating-payment-data/import-payment-details-for-recurring-payments/2026-09-15.md"
tags: [adyen, tokenization, recurring-payments, migration]
---

## Overview

The 2026-12-27 guide describes migrating recurring contracts from another payment provider. The merchant encrypts a UTF-8 RFC 4180 CSV with the PGP public key from Adyen Support or its Adyen contact and sends it to Adyen. Adyen imports the file and returns per-line results (lines 19–41, 203–214).

## Key takeaways

Use a header and one contract per subsequent line. Names and values are case-sensitive. Multiline fields are prohibited. Limits are 1,000,000 lines and 1 GB. The common table requires a shopper-unique ShopperReference of at least three characters without personal information (lines 25–35, 61).

Cards require number and expiry. For Visa and Mastercard Subscription or UnscheduledCardOnFile series, supply the initial transaction’s networkTxReference. Omission risks soft declines and assessment fees. Mastercard transactionLinkId imports only with networkTxReference. Other schemes permit a fallback only while they allow static values (lines 83–106).

Optional SEPA mandate imports require an identifier of at most 35 characters and a signature date. PayPal requires BillingAgreementId beginning B- or PaypalVaultId. Separate third-party payout instructions call for all PayPal fields (lines 121–140, 159–168).

Success means the line imported. Skipped typically indicates missing essential data. Allow new headers and contact Support for optional status fields or provide your public key for encrypted results (lines 203–238).

> [!warning] Contradiction
> Conflict between the 2026-09-15 recurring PayPal requirement for BillingAgreementId (lines 159–167) and the 2026-12-27 table, which allows PaypalVaultId instead and requires each identifier when the other is absent (lines 159–168). BillingAgreementId still must begin B-. Both captures separately say third-party payouts require all listed PayPal fields, leaving tension with the conditional entries and the instruction to identify an unused PayerId as null. The unchanged example uses a billing agreement and does not settle the payout exception (both captures, lines 43–50). The 2026-12-27 SEPA table adds a 35-character maximum for SepaMandateId. Mandate import remains optional and the signature date remains required when the identifier is included (2026-09-15 and 2026-12-27, lines 123–140). Neither capture establishes when enforcement began.

## Related

- [[adyen]] · [[adyen-tokenization]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen migration guide describes importing recurring payment details from another payment service provider. The merchant supplies a CSV of recurring contracts, encrypts it with a PGP public key from Adyen Support or an Adyen contact, and sends it to Adyen; Adyen performs the import and sends an output file with per-detail results. It is a provider-assisted file migration, not an API call or proof that any specific contract was imported or can be charged.

### Key takeaways · 2026-09-15

- Input is RFC 4180 CSV in UTF-8, one recurring contract per data line. Field names and values are case-sensitive; multi-line fields are disallowed; the stated limits are 1,000,000 lines and 1 GB. `ShopperReference` is shopper-unique, at least three characters, case-sensitive, and should not contain name, email or other PII. Fields vary by payment method, so the common table and method-specific sections must be read together.
- Card imports require card number and expiry data. For Visa and Mastercard Subscription or UnscheduledCardOnFile series, the guide marks initial-transaction `networkTxReference` as required and warns that missing scheme identifiers may cause soft declines and non-compliance assessment fees. Mastercard `transactionLinkId` is imported only if `networkTxReference` is also provided. For other schemes the guide recommends the initial-transaction reference and describes temporary static-value handling; that should not be generalized to Visa or Mastercard.
- Separate input sections cover card, address, SEPA, ACH, PayPal and Klarna details, plus an optional auxiliary CSV to remap old shopper references to new references. For example, Klarna recurring support varies by payment method and country/region. The `RecurringContract` input describes ONECLICK, RECURRING and PAYOUT uses; an example CSV row is not evidence of a currently eligible payment method or payout route.
- The output reports migration status, identifiers and method/card metadata. `Success` means a line imported; `Skipped` can reflect missing essential data, and `statusMessage` reports why a card could not be imported. Adyen warns that it will add output fields, so parsers must tolerate new headers. Optional output status fields require contacting Support. An encrypted output file requires providing Adyen with the merchant's public key.

### Detail locators · 2026-09-15

- `## Input file format` and `## Input file fields`: CSV format, encryption, shared fields, and `RecurringContract` semantics.
- `### Card fields`: card expiry alternatives, scheme transaction identifiers and Mastercard linkage. `### Address fields` through `### Recurring Klarna payment fields`: conditional method-specific input; `### Shopper reference re-mapping (optional auxiliary file)` describes the second file.
- `## Output file`: `Success`/`Skipped`, returned references, optional status columns, evolving headers and sample output.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-tokenization]]

## Raw Sources

- [[raw/adyen/docs/development-resources/migrating-payment-data/import-payment-details-for-recurring-payments/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/development-resources/migrating-payment-data/import-payment-details-for-recurring-payments/2026-09-15|Adyen recurring payment detail import guide (2026-09-15 snapshot)]]
