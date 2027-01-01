---
title: "Stripe — Connector for NetSuite field mappings"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/field-mappings"
raw_files:
  - "stripe-use-stripe-apps-netsuite-field-mappings-2026-11-07.md"
tags: [stripe, netsuite]
---

## Overview

The November 7, 2026 guide described how users could configure static defaults and dynamic Stripe-to-NetSuite field mappings in the Stripe Connector for NetSuite to support reporting, categorize records and supply required values for record creation (L7–L20).

## Key takeaways and detail locators

- Both methods were available under **Settings** > **Field mappings** in the connector app. Static defaults could supply values absent from Stripe on any record the connector created. Missing required values caused record creation to fail (L16–L20).
- Invoice headers used `invoice` and line items used `invoice_item`. The guide’s required `Class` example used `klass_id` with internal ID `5` for `Corporate` at each applicable level. Missing header and line fields could produce the same error. The guide suggested trying a line mapping if the header mapping alone failed (L22–L40).
- The NetSuite API used `klass` for `Class`. The `_id` suffix indicated a record reference or dropdown, while `_date` required a Unix timestamp. Custom field names had to avoid the `_id` suffix (L38, L54).
- Dynamic mappings retrieved Stripe field values and wrote them to NetSuite. The payment example mapped `metadata.company_id` to `custbody_company_identifier` on `customer_payment`. A separate static default example used revenue recognition rule ID `123` on `service_sale_item` (L44–L60).
- Either method could override the connector’s standard mappings. A dynamic mapping took precedence over a static default on the same NetSuite field (L64–L66).
- Setting `customer.entity_id` to `null` allowed NetSuite to resume copying `company_name` into the entity ID. The guide identified uniqueness as a NetSuite requirement (L68–L76).

> [!warning] Contradiction
> The guide said the connector used the Stripe customer ID to ensure a unique NetSuite entity ID, yet advised users to avoid the Stripe customer ID and use a unique ID instead. It did not explain how the customer name would satisfy uniqueness after the override (L68–L76).

## Related

- [[stripe]]
- [[stripe-netsuite]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-field-mappings-2026-11-07|use-stripe-apps/netsuite/field-mappings · 2026-11-07]]
