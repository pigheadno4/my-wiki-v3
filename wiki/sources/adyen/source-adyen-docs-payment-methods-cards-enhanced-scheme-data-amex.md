---
title: "Adyen American Express enhanced scheme data (historical guide)"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cards/enhanced-scheme-data/amex"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/cards/enhanced-scheme-data/amex/2026-12-27.md"
  - "adyen/docs/payment-methods/cards/enhanced-scheme-data/amex/2026-09-15.md"
tags: [adyen, cards, american-express, enhanced-scheme-data, online-payments, historical]
---

## Overview

Adyen’s 2026-12-27 guide describes enhanced scheme data (ESD) that merchants can submit for US domestic American Express transactions for additional fraud protection or reporting. American Express offers no financial incentive for sending ESD (lines 15–19).

## Key takeaways

Send the fields for the applicable category in the request that includes ESD. Each tab refers merchants to separate guidance for request selection and field formats. The field links point to Checkout /payments under enhancedSchemeData. The guide does not establish which capture routes support each category (lines 23, 27–36, 40, 44–49, 53, 57–67, 71, 75–88).

Level 2 requires a customer reference number, total tax amount and destination postal code. Level 3 marks seven itemDetailLines fields as required (lines 25–36). Lodging marks all six fields as required, including folio.number and lodgingChargeType (lines 42–49). Car rental requires agreement and renter details plus pickup and return information. The rentalClassId Required cell is blank (lines 55–67). Airline marks six fields as required and leaves the Required cells blank for all eight legs fields (lines 73–88). These requirements apply within the relevant ESD category.

> [!warning] Contradiction
> Conflict between the documented field lists affects which names merchants should use. On 2026-09-15, the guide named Checkout /payments or Payment API v68 /capture and linked fields through additionalData (lines 23–36, 42–51, 57–71, 77–94). On 2026-12-27, it refers merchants to separate request-selection guidance and links fields under enhancedSchemeData in Checkout /payments (lines 23–36, 40–49, 53–67, 71–88). Level 2/3 now uses levelTwoThree.customerReferenceNumber, destination.postalCode and itemDetailLines. Lodging lists folio.number, lodgingChargeType and rooms where September listed folioNumber, specialProgramCode and room[itemNr]. Car rental groups dates and locations under pickupInfo and returnInfo. Airline uses nested ticket and travelAgency fields and plural legs with camelCase names. Both captures retain US domestic scope, the same purposes and no financial incentive (lines 17–19 in each). Rental class and airline leg fields remain unmarked (2026-09-15 lines 71, 87–94 and 2026-12-27 lines 67, 81–88). The revised wording does not establish removal of capture support, equivalence of old and new field values or an effective migration date. Both captures retain the same 2023-06-08 modification date (line 11 in each).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] child guide, last modified **2023-06-08** and captured 2026-09-15, lists American Express enhanced scheme data (ESD) for **US domestic transactions**. It presents the data as additional fraud protection or reporting information and explicitly says there is **no financial incentive** for sending it to American Express (raw lines 15–19). It is a field reference within [[adyen-online-payments]], not proof that a merchant/MCC is eligible, the ESD was accepted, or a payment was authorized, captured or settled. The related [[source-adyen-docs-payment-methods-cards-enhanced-scheme-data|ESD overview]] separately states the Advanced-flow/webhook prerequisites and MCC exclusions; this child field list does not override those conditions.

### Key takeaways · 2026-09-15

- The child page says to send its data in a **/payments** or **/capture** request and links **Checkout latest /payments** versus **Payment API v68 /capture** (raw lines 21–23, 40–42, 55–57, 75–77). Those are distinct API routes; the parent ESD overview says Checkout **/payments/{paymentPspReference}/captures** does not support car-rental or lodging ESD in its snapshot. Do not infer support for those types from this page's generic `/capture` label.
- The **Level 2/3** tab marks customer reference, total tax amount and destination postal code for Level 2, and item product code, description, quantity, unit of measure, commodity code, total amount and unit price for Level 3 as required in its table (raw lines 21–36). These are table requirements for the named ESD type, not a statement that all transactions require every ESD category.
- Separate **lodging** (raw lines 38–51), **car rental** (raw lines 53–71), and **airline** (raw lines 73–94) tables mark fields required within those categories. The rental-class ID row and airline leg rows have blank Required cells (raw lines 71, 87–94). Refer to the raw tables for exact field names and linked parameter definitions; the page gives no runnable request or response example and no error or outcome semantics.
- The source's 2023-modified field lists and links are historical. Current scheme/merchant eligibility, API version compatibility and formatting need separate authority; this page's listing alone does not establish a fee benefit or a completed payment.

### Detail locators · 2026-09-15

- US-domestic scope and no-financial-incentive statement: raw lines 15–19.
- Level 2/3 endpoint links and required-field table: raw lines 21–36.
- Lodging endpoint links and required-field table: raw lines 38–51.
- Car-rental endpoint links, required fields and blank rental-class Required cell: raw lines 53–71.
- Airline endpoint links, required fields and blank leg Required cells: raw lines 73–94.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-cards-enhanced-scheme-data]]
- [[adyen-payment-capture]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/cards/enhanced-scheme-data/amex/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/cards/enhanced-scheme-data/amex/2026-09-15|Full pinned Amex ESD field guide]]
