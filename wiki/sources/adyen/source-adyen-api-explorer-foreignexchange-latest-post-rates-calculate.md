---
title: "Adyen Foreign Exchange API v1: calculate currency amounts and rates"
type: source
date_ingested: 2026-10-31
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/foreignexchange/latest/post/rates/calculate"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/foreignexchange/latest/post/rates/calculate/2026-12-27.md"
  - "adyen/api-explorer/foreignexchange/latest/post/rates/calculate/2026-09-15.md"
tags: [adyen, foreign-exchange, currency-conversion, api]
---

## Overview

The 2026-12-27 Foreign Exchange API v1 reference describes POST /rates/calculate. A caller requests currency calculations for split payments or refunds. Adyen returns calculation data that the caller can use in payment requests. A 200 response confirms the calculation operation alone. The reference lists test and live servers under /fx/api/v1 (lines 5–15, 59–74).

## Key takeaways

The request table marks exchangeCalculations as required. Each entry requires exchangeSide (buy or sell on the source amount), sourceAmount, targetCurrency and type (splitPayment or splitRefund). The source amount requires a three-character ISO currency code and an integer value in minor units (lines 19–28).

The 200 response array and its entry fields are optional. Each sourceAmount or targetAmount present requires currency and value. The appliedExchangeRate includes Adyen’s markup. The reference specifies no array-size limit, supported-pair list or rate-lock duration (lines 19–28, 59–74).

The 401, 403 and 422 schemas make invalidFields optional but require message, name and value in each entry. The 403 example mentions token policy resources without establishing an FX credential role. The 422 example illustrates invalid currency and a negative source value (lines 77–131, 183–221).

> [!warning] Contradiction
> Conflict between the 2026-09-15 422 schema and example is visible in the earlier capture. The wiki finds that both invalidFields entries omitted the required value (lines 124–127, 208–217). The 2026-12-27 example supplies the strings "EURO" and "-100" (lines 124–127, 208–219). The 2026-10-31 wiki summary overstated the evidence by categorically ruling out execution of a payment, conversion, refund or settlement. Both captures document calculation and possible later use in payment requests. Neither establishes those downstream outcomes or provides an explicit guarantee about side effects (2026-09-15 and 2026-12-27, lines 5–7, 59–74). December clarifies the amount descriptions and reorders the error item fields without changing their types or requiredness (both dates, lines 25–26, 69–73, 86–89, 105–108, 124–127).

## Related

- [[adyen]] · [[adyen-currencies-and-fx]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This captured Foreign Exchange API v1 reference documents `POST /rates/calculate`, which calculates amounts and rates for a proposed transaction currency conversion. It returns calculation data that may be used in payment requests; the response does not execute a payment, conversion, refund, or settlement. See [[adyen]] and [[adyen-currencies-and-fx]].

### Key takeaways · 2026-09-15

- The request schema requires `exchangeCalculations`, an array whose entries require `exchangeSide` (`buy` or `sell`), `sourceAmount` (three-character currency and integer value in minor units), `targetCurrency`, and transaction `type` (`splitPayment` or `splitRefund`). It gives no array-size, supported-pair, quote-duration, or rate-lock constraint.
- A 200 response may contain calculation entries with `targetAmount` and `appliedExchangeRate`; the latter includes Adyen's markup. The page does not break out a separate fee or promise that a later transaction uses the same rate.
- Listed errors are 401, 403 and 422. The 422 example illustrates invalid currency and negative source value; it is example validation evidence, not a complete rule set. The 403 example mentions token-policy resources, so it does not establish an FX-specific permission requirement.
- The capture lists test and live `/fx/api/v1` server URLs. Their listing and the `latest` page URL do not prove account eligibility, current pair availability, or a fixed current API release.

### Detail locators · 2026-09-15

- Purpose and test/live server URLs: pinned raw lines 5–15.
- Required request fields and example: pinned raw lines 19–56.
- 200 response fields and calculation example: pinned raw lines 57–74, 133–169.
- Error schemas and examples: pinned raw lines 77–131, 171–219.

### Related · 2026-09-15

- [[adyen-currencies-and-fx]] — currency and conversion concept.
- [[source-adyen-docs-development-resources-currency-codes]] — separate minor-unit reference.

## Raw Sources

- [[raw/adyen/api-explorer/foreignexchange/latest/post/rates/calculate/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/foreignexchange/latest/post/rates/calculate/2026-09-15|Captured POST /rates/calculate API Explorer page]]
