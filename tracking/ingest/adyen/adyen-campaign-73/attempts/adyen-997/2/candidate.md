---
title: "Adyen car-rental enhanced scheme data"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cards/enhanced-scheme-data/car-rental"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/cards/enhanced-scheme-data/car-rental/2026-12-27.md"
  - "adyen/docs/payment-methods/cards/enhanced-scheme-data/car-rental/2026-09-15.md"
tags: [adyen, cards, enhanced-scheme-data, car-rental]
---

## Overview

Adyen’s December 27, 2026 guide covers car-rental enhanced scheme data (ESD) for US domestic commercial and consumer card transactions. Businesses must meet the general ESD requirements and have an eligible MCC. Mastercard and Visa cover 3351–3500, 7512 and 7513. Only Mastercard covers 7519. The stated aims are to prevent Visa commercial rate downgrades and qualify for Mastercard industry rates (lines 19–46).

## Key takeaways

Send car-rental ESD in enhancedSchemeData.carRental using the same fields across supported requests. For automatic or delayed automatic capture, use /sessions for the Sessions flow on Checkout API v72 or later, or /payments for the Advanced flow. For manual single or multiple partial capture, use Checkout /payments/{paymentPspReference}/captures. Check for a successful response (lines 50–63).

Required fields are rentalAgreementNumber, renterName, pickupInfo.date and the returnInfo fields city, stateOrProvince, countryCode, locationId and date. Both dates require yyyy-MM-dd. Lines 71–116 give field formats, limits and optional rates, charges and indicators.

The Java, PHP, C#, JavaScript, Go and TypeScript payment and capture examples omit both required dates. The curl, Python and Ruby examples include them (lines 120–841 and 843–1470). Both curl examples lack a line continuation after -X POST (lines 131–132 and 854–855). Test cards appear at lines 1472–1479.

> [!warning] Contradiction
> Conflict. On 2026-09-15, the guide explicitly excluded car-rental ESD from Checkout capture requests. Merchants with an existing Classic API integration could send this data through /capture for manual single or multiple partial capture. For automatic or delayed automatic capture, the guide recommended Checkout /payments (lines 36–41 and 54–66). The prose named additionalData.carRental for payment and additionalData.enhancedSchemeData.carRental for capture, while both examples used flat carRental.* keys under additionalData (lines 120–144 and 153–186). On 2026-12-27, the guide explicitly directs merchants to send car-rental ESD in Checkout /payments/{paymentPspReference}/captures for manual single or multiple partial capture. For automatic or delayed automatic capture, it retains /payments for Advanced and adds /sessions for Sessions on Checkout API v72 or later. The earlier Advanced-only summary no longer applies. All supported requests share enhancedSchemeData.carRental, and merchants should check for a successful response (lines 50–67). The v72 test requests illustrate the revised object (lines 127–178 and 850–892). The revised field table groups pickup and return details, specifies yyyy-MM-dd dates and adds types and limits (2026-09-15 lines 68–90 and 129–143, 2026-12-27 lines 71–116). The US domestic scope, card categories and scheme-specific MCC restrictions remain unchanged (2026-09-15 lines 17–34 and 43–52, 2026-12-27 lines 19–46). December’s omission of Classic and the former payment-only instructions for travelEntertainmentAuthData.market and travelEntertainmentAuthData.duration does not establish Classic withdrawal or permission to send those fields at capture.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] guide covers car-rental enhanced scheme data (ESD) for **US domestic** card transactions by businesses with eligible travel-related MCCs. It names rental dates and agreements as industry data and describes conditional Visa downgrade prevention and Mastercard industry-rate qualification. Sending the fields does not by itself establish merchant eligibility, a particular interchange rate, or payment/capture success. This child guide inherits the parent ESD requirements, including its Advanced-flow online integration and webhook prerequisites. [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- Eligible MCCs in this snapshot are **3351–3500, 7512, and 7513** for Mastercard and Visa, and **7519** for Mastercard only. The page limits car-rental ESD to commercial and consumer cards. These are stated categories, not evidence that a specific merchant or card is enabled. See raw lines 17–52.
- For automatic or delayed automatic capture, the guide's prose recommends car-rental ESD in Checkout API `/payments` under `additionalData.carRental`; its adjacent Checkout v72 example instead puts flat `carRental.*` keys directly in `additionalData` (raw lines 58, 65, 120–129). Neither shape is verified here as an executable schema. For manual single/multiple partial capture, it points to Classic API `/capture`, because Checkout API does **not** support car-rental ESD in capture requests. The `travelEntertainmentAuthData.market` and `.duration` fields are payment-request-only. Do not transfer this Classic capture route to Checkout capture. See raw lines 32–41 and 54–66.
- The guide marks rental agreement number, renter name, return city/state/country/location ID, checkout date, and return date as required; other listed fields include rate, rental days, location, tax/fuel/insurance and one-way charges. The table's precise field names and its required column are at raw lines 68–90. These are guide-level fields, not a complete API schema.
- There are material source inconsistencies: the “Send car rental data” section begins “Include airline data,” despite the car-rental heading and fields; the Checkout payment prose names `additionalData.carRental`, while its example uses flat `additionalData` `carRental.*` keys; Classic capture prose names `additionalData.enhancedSchemeData.carRental`, while its example also uses flat `additionalData` `carRental.*` keys. The examples also place `-X POST` on a line without the joining backslash before `-d`, and include raw **test** card data. Treat snippets as illustrations to check against the relevant API/version and card-data-handling requirements, not copy-ready live requests. See raw lines 58–66, 120–129 and 150–188.

### Detail locators · 2026-09-15

- MCC/scheme table and Checkout-vs-Classic capture limit: raw lines 26–59.
- Required and other car-rental fields: raw lines 68–90.
- Checkout API v72 TEST `/payments` and Classic Payment API v72 TEST `/capture` examples: raw lines 94–188. A test-card table follows at raw lines 190–197.
- The linked parent ESD overview owns general eligibility and invalid/incomplete-data behavior; this page's links alone do not establish actual fee savings or an authorization result.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[adyen-payment-capture]]
- [[adyen]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/cards/enhanced-scheme-data/car-rental/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/cards/enhanced-scheme-data/car-rental/2026-09-15|Adyen car-rental ESD snapshot]]
