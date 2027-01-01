---
title: "Adyen airline enhanced scheme data"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cards/enhanced-scheme-data/airline"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/cards/enhanced-scheme-data/airline/2026-12-27.md"
  - "adyen/docs/payment-methods/cards/enhanced-scheme-data/airline/2026-09-15.md"
tags: [adyen, cards, airline, enhanced-scheme-data]
---

## Overview

Adyen’s December 27 guide covers optional airline enhanced scheme data (ESD) for eligible US domestic card transactions. Merchants can use it to avoid Visa commercial rate downgrades or qualify for Mastercard industry rates. General ESD requirements also apply (lines 19–35).

## Key takeaways

Mastercard and Visa cover consumer and commercial cards under MCCs 3000–3350 and 4511. Under MCC 4722, Mastercard consumer payments receive an automatic discount and commercial payments can use Level 2/3 data instead. Visa requires airline data for the discount on card-present consumer and commercial payments, waives that requirement for card-not-present payments and prohibits Level 2/3 data for Visa commercial transactions (lines 34–56).

When sending airline ESD, use enhancedSchemeData.airline. For automatic or delayed automatic capture, use /sessions for Sessions on Checkout API v72 or later or /payments for Advanced. For manual single or multiple partial capture, use /payments/{paymentPspReference}/captures. Check for a successful response (lines 58–77).

The shared table requires passengerName, separate passenger names, airline code, ticket number and issue date, and six leg fields including departure-local travel time. Adyen truncates passengerName and optional customerReferenceNumber beyond 20 characters (lines 81–109).

The table specifies surname first, followed by first name or initials and title. Both curl examples show John Smith in first-name order without a title (lines 81–83, 174, 219–223, 1135 and 1180–1184). Both Java examples omit required ticket.issueDate (lines 88, 262–264 and 1223–1225). The examples establish no runtime acceptance. Test cards appear at lines 1990–1997.

> [!warning] Contradiction
> Conflict between the payment instructions captured on 2026-09-15 and 2026-12-27. On 2026-09-15, the guide specified additionalData.airline in /payments for automatic and delayed automatic capture, with separate payment and capture field mappings. Manual single or multiple partial capture used enhancedSchemeData.airline in /payments/{paymentPspReference}/captures (lines 56–88). On 2026-12-27, the guide specifies enhancedSchemeData.airline with common fields across supported requests. Automatic and delayed automatic capture now distinguish Sessions through /sessions on Checkout API v72 or later from Advanced through /payments. The manual partial capture endpoint and object remain unchanged. December adds a successful-response check (lines 58–77). September’s v72 test examples established no minimum (lines 97 and 155). December explicitly qualifies Sessions only. Neither capture establishes whether or when the older payment fields stopped working.
>
> The 2026-09-15 capture table misspelled the departure field as legs.depatureAirportCode, while its capture example used departureAirportCode. The payment example omitted required issue_date (lines 80–82, 118–147 and 188). The 2026-12-27 table uses legs.departureAirportCode, requires both passengerName and separate passenger names, and specifies field formats and limits (lines 79–140). Both December curl examples include ticket.issueDate and the corrected airport spelling (lines 182–197 and 1143–1158). Both nevertheless show John Smith in first-name order without the title specified by the surname-first format (lines 81–83, 174, 219–223, 1135 and 1180–1184). Some SDK examples still omit the required issue date, including Java for both endpoints (lines 88, 262–264 and 1223–1225). These discrepancies establish no runtime acceptance or rejection. US domestic scope, MCC and scheme restrictions, and test cards remain unchanged (2026-09-15 lines 17–54 and 214–221, 2026-12-27 lines 19–56 and 1990–1997).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen guide for adding airline enhanced scheme data (ESD) to eligible US domestic card transactions by merchants with specified travel MCCs, aiming for scheme-specific interchange treatment. It was last modified 2023-04-06 and captured 2026-09-15. The page says its own limits supplement the parent ESD requirements, which must be checked separately. The historical eligibility and interchange statements are not proof of merchant qualification, a discounted rate, authorization, capture or settlement.

### Key takeaways · 2026-09-15

- Eligible MCCs listed for Mastercard and Visa are 3000–3350 and 4511; the page says airline data may be sent for commercial and consumer cards. MCC 4722 is limited: Mastercard consumer transactions automatically get a discount and commercial ones can instead submit Level 2/3 data; Visa card-present consumer/commercial transactions must send airline data for a discount, card-not-present transactions need not, and Visa commercial transactions cannot send Level 2/3 data. Preserve scheme, card and channel conditions; a payment or POS link does not broaden the rule (raw lines 26–54).
- Capture setting determines endpoint and field container: automatic or delayed automatic capture sends `additionalData.airline` with `/payments`, while manual single or multiple partial capture sends `enhancedSchemeData.airline` with `/payments/{paymentPspReference}/captures`. The page gives no API minimum; v72 appears in examples, not as a stated requirement (raw lines 56–68, 92–212).
- Its payment/capture mapping marks airline code, ticket number, passenger name, carrier code, class of travel, destination, travel date, departure airport, flight number and issue date as required; stopover/fare/tax/reservation/travel-agency fields are shown without that mark. The capture-column table spells the required departure airport field `legs.depatureAirportCode`, but the capture sample uses `departureAirportCode`; verify the authoritative schema before implementation. The `/payments` example also omits the table’s required `issue_date`. Do not treat either example as a complete validated payload (raw lines 69–88, 96–148, 154–212).
- The `/payments` example includes plain card number/CVC values and a test endpoint, and the testing section lists test cards. This is illustrative source material, not authorization to handle live raw card data or evidence of PCI compliance. The examples have idempotency-key placeholders but show no result, webhook, interchange assessment or funds receipt (raw lines 94–147, 150–221).

### Detail locators · 2026-09-15

- MCC/scheme/card-present eligibility and parent-requirements boundary: raw lines 19–54.
- Capture-mode endpoint selection and required/optional field mapping: raw lines 56–88.
- Versioned test request illustrations and field-name discrepancy: raw lines 90–212.
- Test-card fixtures: raw lines 214–221.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/cards/enhanced-scheme-data/airline/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/cards/enhanced-scheme-data/airline/2026-09-15|Adyen airline ESD guide snapshot]]
