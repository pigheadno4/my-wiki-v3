---
title: "Stripe — Retrieve a Tax Calculation"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/calculations/retrieve"
raw_files:
  - "stripe-changelog-acacia-2024-09-30-retrieves-tax-calculation-api-2026-11-07.md"
  - "stripe-api-tax-calculations-retrieve-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-calculations]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/tax/calculations/{id}`. The Calculation ID is required. The endpoint retrieves an unexpired Tax Calculation and returns a Tax Calculation when found, or a “not found” error otherwise. This capture gives no exact HTTP code or separate expiration error mapping (Retrieve raw lines 5–7, 18–22 and 108–115).

The `2026-10-28.endive` secret-key fixture shows a non-live response with `expires_at` and `line_items`. The prerequisite Create request expands `line_items`, and the example GET does not send `expand`. The separate [[source-stripe-api-tax-calculations-object|Calculation object reference]] documents that `line_items` is omitted by default and can be requested through `expand`. The Retrieve fixture does not establish the default response or a duration for lookup eligibility (Retrieve raw lines 13–22, 26–69 and Calculation object raw lines 111–115).

## September 2024 Acacia Tax Calculation retrieval window

The `2024-09-30.acacia` changelog introduces Tax Calculation retrieval by Calculation ID. It says Tax Calculations expire after 90 days and cannot be accessed afterward. It does not give an exact expiry error response. Keep this historical lookup window separate from the November retrieval fixture and the [[source-stripe-checkout-collect-taxes#Record Transaction|tax transaction recording workflow]] (Changelog raw lines 5–21 and 65–72). See the [[source-stripe-api-tax-calculations-object#Expiry and line items|Calculation object]] for the separate expiry field and line-item scope.

The SDK change tables list `retrieve` for Ruby, PHP, Java and Node.js, and `Get` for Go and .NET. Python lists no binding change. Package upgrade instructions appear separately (Changelog raw lines 23–61 and 76–149).

## Related Pages

- [[stripe-tax#Payment Intents: Full Tax API]] — Stripe Tax workflow.
- [[source-stripe-api-tax-calculations-create]] — Calculation creation.
- [[raw/stripe-api-tax-calculations-line-items-2026-11-07|List an unexpired Calculation's line items]] — Separate line-item collection.
- [[source-stripe-checkout-collect-taxes#Record Transaction]] — Separate recording workflow and its own expiry scope.

## Raw Sources

- [[raw/stripe-changelog-acacia-2024-09-30-retrieves-tax-calculation-api-2026-11-07|Tax Calculation retrieval by ID and 90-day window, API 2024-09-30.acacia]]
- [[raw/stripe-api-tax-calculations-retrieve-2026-11-07|Retrieve a Tax Calculation API, captured 2026-11-07]]
