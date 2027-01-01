---
title: "Adyen card-scheme data for payment facilitators (historical guide)"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cards/payment-facilitators"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/cards/payment-facilitators/2026-12-27.md"
  - "adyen/docs/payment-methods/cards/payment-facilitators/2026-09-15.md"
tags: [adyen, cards, payment-facilitators, sub-merchants, online-payments, historical]
---

## Overview

The 2026-12-27 Adyen guide covers Checkout POST /payments authorizations by payment facilitators processing Visa, Mastercard and American Express transactions for sub-merchants. It treats the sub-merchant as Merchant of Record for these scheme data requirements. Registered facilitators using Adyen for Platforms are directed to separate guidance (lines 21–29, 85–86).

## Key takeaways

For each authorization, provide the sub-merchant’s unique ID, accurate statement name and location as the transaction location. For Mastercard and American Express, obtain the required aggregator prefix from Adyen Support (lines 29–34).

Send the same four-digit sub-merchant MCC in top-level mcc for acquirer-account selection and additionalData.subMerchant.subSeller1.mcc for scheme messages. For cancellations, captures and refunds, Adyen automatically populates sub-merchant details from the initial payment (lines 38–45).

Use subSeller1. Outside Adyen for Platforms, set additionalData.subMerchant.numberOfSubSellers to 1. The address and contact table requires taxId only in Brazil and postalCode without dashes only in Brazil, Canada, the United States and domestic in-person payments in Ireland (lines 47–66).

The guide says two account properties are collected automatically but lists three. Do not manually send paymentFacilitatorIds, amexCapnSubmitterId or aggregatorPrefix (lines 68–76). The test v72 example shows both MCC fields but omits Brazil’s required taxId (lines 78–119).

> [!warning] Contradiction
> Conflict. On 2026-09-15, the guide required the sub-seller MCC only in Brazil and showed neither MCC field in its test request (lines 36–48, 73–104). On 2026-12-27, it instructs facilitators following this guide to send the same four-digit sub-merchant MCC in two fields for each covered sub-merchant card transaction. Adyen uses top-level mcc to select an acquirer account based on configured MCCs. additionalData.subMerchant.subSeller1.mcc supplies scheme messages and cannot replace top-level mcc (lines 38–43, 54–58, 80–85, 104–116). The Brazil-only restriction still applies to taxId. The non-Platforms seller count remains 1, although the test example changes numeric 1 to the string "1" (2026-09-15 lines 45–48, 92 and 2026-12-27 lines 55–58, 106). Both captures direct registered Platforms facilitators to separate guidance and say Adyen automatically populates sub-merchant details from the initial payment for cancellations, captures and refunds. Both count two automatically collected fields but list three (2026-09-15 lines 19–23, 36, 58–66 and 2026-12-27 lines 21–25, 45, 68–76). The documentation change establishes neither an effective date for live routing changes nor a change in API type enforcement.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] card guide, last modified **2024-01-29** and captured 2026-09-15, describes sub-merchant data sent with a payment facilitator's Checkout **/payments authorization** for Visa, Mastercard and American Express scheme requirements. In this page's facilitated-transaction framing, the sub-merchant is considered **Merchant of Record** for those data points (raw lines 15–27). The statement does not establish the legal seller, payee, settlement or funds owner for a different model or transaction. A registered facilitator **using Adyen for Platforms** is explicitly sent to its separate Platforms guide (raw lines 19–21); this page's one-sub-seller parameter rule is qualified for facilitators **not using AfP** (raw line 45). The main route is [[adyen-online-payments]], with [[adyen-platforms]] as a distinct product path.

### Key takeaways · 2026-09-15

- For each authorization, the page requires a unique sub-merchant identifier, an accurate statement name and the sub-merchant's location as transaction location. Mastercard and American Express name handling includes an aggregator prefix, for which it directs the facilitator to Adyen Support (raw lines 27–32).
- Send `AdditionalDataSubMerchant` under `additionalData.subMerchant.subSeller1.[parameter]` in the initial **/payments** `additionalData`; the page fixes `subSellerNr` to **1** and says `numberOfSubSellers` must be **1** for facilitators not using AfP (raw lines 34–46). It says Adyen automatically populates sub-merchant details from the initial payment for later **cancellations, captures and refunds** (raw line 36). That describes metadata reuse, not successful modification or settlement.
- The table details ID, name, address/location, email and phone, with conditional Brazil CPF/CNPJ tax ID and MCC, and postal code specifically for Brazil, Canada, the US and domestic in-person payments in Ireland (raw lines 43–56). Consult the linked Checkout API for exact parameter formatting rather than treating this snapshot table as the complete current contract (raw line 38).
- **Source inconsistency:** the automatic-collection paragraph says there are **two** additional data points, then enumerates **three**: `paymentFacilitatorIds`, `amexCapnSubmitterId` and `aggregatorPrefix` (raw lines 58–66). It says not to submit those manually. The sample is a **test Checkout v72 /payments request** with raw card fields and placeholder sub-merchant data (raw lines 68–104); it is not proof of PCI scope, live enablement, authorization or capture. The sample omits the conditional Brazil tax/MCC fields and is not a universal country template.

### Detail locators · 2026-09-15

- Facilitator/product routing, card-scheme scope and scoped Merchant-of-Record wording: raw lines 15–27.
- Required transaction identity, statement name, location and Support prefix route: raw lines 27–32.
- Initial authorization, later-modification metadata reuse, parameter family and one-seller rules: raw lines 34–46.
- Region-conditional field table and automatic-field count/list conflict: raw lines 43–66.
- Test v72 raw-card request illustration: raw lines 68–104.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[adyen-platforms]]
- [[source-adyen-docs-platforms-online-payments-payment-facilitators]] — separate AfP online facilitator path.
- [[source-adyen-docs-payment-methods-cards]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/cards/payment-facilitators/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/cards/payment-facilitators/2026-09-15|Full pinned card payment-facilitator guide]]
