---
title: "Klarna for airlines | Adyen Docs"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/klarna/airlines"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/klarna/airlines/2026-12-27.md"
  - "adyen/docs/payment-methods/klarna/airlines/2026-09-15.md"
tags: [adyen, klarna, airlines, travel, online-payments]
---

## Overview

When a shopper chooses Klarna for an airline payment, the merchant must include travel data and line items in the /sessions or /payments request. Both endpoints require additionalData.additionalDataAirline, including a separate primary passenger name alongside the numbered passenger details (2026-12-27, lines 21, 27–45 and 98–116).

## Key takeaways

Supply passenger_name in LAST_NAME/FIRST_NAME TITLE format. Values longer than 20 characters are truncated. Both endpoints’ examples use airline.passenger_name alongside the numbered fields (2026-12-27, lines 40–45, 58–64, 81–87, 111–116, 129–135 and 152–158).

Include an alphanumeric customer reference, each leg’s three-letter IATA airport codes, two-letter carrier accounting code and travel time in yyyy-MM-dd HH:mm format. Give each passenger’s first name, last name and traveller type (mr, mrs or ms). Number legs and passengers even for a single item (lines 31–45 and 102–116).

Each line item requires quantity, description of up to 10,000 characters and amountIncludingTax in minor units (lines 173–191).

Optional additionalData.openinvoicedata.merchantData must follow Klarna’s Base64-encoded JSON specification. Klarna’s risk engine ignores incorrectly formatted data without returning a Klarna validation error (lines 92–96 and 163–167).

Klarna supports immediate capture because bookings lock at payment. Manual capture remains the default supported flow (lines 193–195).

> [!info] Documentation changes
> On 2026-09-15, both airline request tables required numbered passenger details but listed no separate primary passenger name, and the examples omitted it (lines 29–42, 48–85, 97–110 and 116–153). On 2026-12-27, both tables also require passenger_name in LAST_NAME/FIRST_NAME TITLE format, with truncation beyond 20 characters. All four examples show airline.passenger_name alongside the numbered fields (lines 31–45, 58–64, 81–87, 102–116, 129–135 and 152–158). The earlier omission does not establish that the field was optional or when enforcement began. The reference and leg requirements, numbering rule, optional merchantData warning, mandatory line items and support for immediate and default manual capture remain unchanged (2026-09-15, lines 29–42, 87–110 and 155–187 versus 2026-12-27, lines 31–45, 92–116 and 163–195). Neither airline capture establishes a Web Drop-in test restriction, a shipping deadline or an exemption from other capture conditions.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Docs guide adds **airline-specific data** to Klarna `/sessions` or `/payments` requests. It is a supplement to a Klarna payment integration: it defines travel information under `additionalData`, required `lineItems` fields, and an airline capture note. It does not provide a complete checkout or final-outcome flow, or prove any airline's current eligibility. See [[adyen-online-payments]], [[source-adyen-docs-payment-methods-klarna]] and [[adyen]].

### Key takeaways · 2026-09-15

- For both endpoint tabs, `additionalData.additionalDataAirline` is marked required. The listed fields include an alphanumeric customer reference, leg departure/destination three-letter IATA airport codes, two-letter carrier accounting code, travel date/time formatted `yyyy-MM-dd HH:mm`, and passenger first/last name and traveller type (`mr`, `mrs`, `ms`). Each leg/passenger key needs a numeric `[itemNr]` suffix even when only one item exists. The single- and multi-leg JSON blocks are examples, not the whole payment request or proof of valid airport codes.
- Optional `additionalData.openinvoicedata.merchantData` can carry Base64-encoded JSON of relevant product, purchase and customer details following Klarna's specification. **If the format is wrong, Klarna's risk engine will not consume the data and Klarna will not return validation errors for it.** The field being accepted in an API response therefore cannot establish that risk data was consumed. The general Klarna Web Drop-in guide additionally says not to include this field in TEST because test values cause an error; read the exact integration/environment before sending it.
- Both `/sessions` and `/payments` airline `lineItems` tables mark `quantity`, `description` (maximum 10,000 characters) and `amountIncludingTax` (minor units) mandatory. They are method-specific request obligations, not a statement that other line-item fields or airline data are universally optional.
- This airline page says immediate/automatic capture is supported because flight bookings are locked when payment is made, and says the default manual capture flow is also supported. The general Klarna Web Drop-in guide conditions automatic capture on immediate delay plus shipping within 24 hours and otherwise requires manual capture within 90 days. These pages give different contexts; the captured evidence does not settle whether an airline booking bypasses that general shipping condition. Verify the applicable merchant configuration and scheme rule before treating automatic capture as enabled. No capture or settlement outcome is shown here.

### Detail locators · 2026-09-15

- Airline-specific scope and both request routes: raw lines 15–19.
- `/sessions` required airline fields, numbering rule, single/multi-leg fixtures and optional `merchantData` silent non-consumption: `## Additional data`, lines 21–91.
- `/payments` parallel airline fields, numbering rule, fixtures and optional `merchantData` warning: lines 93–159. Field labels vary in whether `airline.` is printed before `leg`; use the selected endpoint's API reference for exact keys rather than treating labels as a complete payload.
- Mandatory airline `lineItems.quantity`, `description` and `amountIncludingTax` in both endpoint tabs: `## Line items`, lines 161–183.
- Airline immediate/manual capture statement: `## Capture payments`, lines 185–187; compare the general Web Drop-in capture conditions in [[source-adyen-docs-payment-methods-klarna-web-drop-in]].

### Related · 2026-09-15

- [[adyen-online-payments]] — provider online-payment context.
- [[source-adyen-docs-payment-methods-klarna]] — product, country and currency overview.
- [[source-adyen-docs-payment-methods-klarna-web-drop-in]] — Web Drop-in field and capture conditions that need context-specific reconciliation.

## Raw Sources

- [[raw/adyen/docs/payment-methods/klarna/airlines/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/klarna/airlines/2026-09-15|2026-09-15 Klarna airline-specific request fields and capture note]]
