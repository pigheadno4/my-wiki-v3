---
title: "GET /paymentInstruments/{paymentInstrumentId}/authorisedCardUsers — Get authorized card users | Adyen"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/balanceplatform/latest/get/paymentInstruments/(paymentInstrumentId)/authorisedCardUsers"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/balanceplatform/latest/get/paymentInstruments/(paymentInstrumentId)/authorisedCardUsers/2026-12-27.md"
  - "adyen/api-explorer/balanceplatform/latest/get/paymentInstruments/(paymentInstrumentId)/authorisedCardUsers/2026-11-02.md"
tags: [adyen, balance-platform, issuing, payment-instruments, api-explorer]
---

## Overview

The 2026-12-27 Adyen Balance Platform API reference documents GET /paymentInstruments/{paymentInstrumentId}/authorisedCardUsers. An API client supplies a card payment instrument ID to retrieve the legal entity IDs of its authorized users. The reference URL uses latest and the listed TEST server uses /bcl/v2 (lines 1–17, 21–27).

## Key takeaways

The only listed request parameter is the required string paymentInstrumentId in the path. The reference specifies no request body, authentication scheme, credential role, pagination, default or result limit (2026-12-27, lines 9–27).

The 200 response marks legalEntityIds as an optional array of strings. The examples show two IDs and an empty array. An empty array differs from an omitted field. Neither example establishes a rule for choosing the response or confirms card activation, user verification or a transaction outcome (lines 21–27, 105–124).

The listed errors are 401 Unauthorized, 403 Forbidden, 404 Not Found and 422 Unprocessable Entity. All top-level error fields are optional. Each object in an included invalidFields array requires the strings message, name and value (lines 30–103). The 403 card-partner restriction and 404 missing instrument are examples, not general eligibility rules (lines 138–164).

> [!info] Documentation changes
> On 2026-11-02, the wiki described the path and response IDs as categorically distinct from account-holder and balance-account IDs. That went beyond the reference. Both 2026-11-02 and 2026-12-27 name the path parameter paymentInstrumentId, leave its description blank and identify the returned values as legal entity IDs without specifying cross-resource ID constraints (both captures, lines 5–17, 21–27). The TEST v2 GET, required path string, optional legalEntityIds array, status codes and error schemas stayed the same (both captures, lines 5–87, 90–103). The 422 description changed from “A request validation error.” (2026-11-02, lines 87–88) to “Unprocessable Entity” (2026-12-27, lines 87–88). Both show the two-ID 200 example (lines 105–117). December adds an empty-array 200 example (2026-12-27, lines 119–124) and retains the 401, 403 and 404 examples (2026-11-02, lines 119–157 and 2026-12-27, lines 126–164). November illustrated 422 with no legal entity tied to the instrument (2026-11-02, lines 159–171). December’s examples end at 404 (2026-12-27, lines 152–164), while 422 remains documented (lines 87–103). The empty success example gives no triggering condition. These edits do not establish a switch from 422 to 200 for an unlinked instrument.

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-11-02

The following summary and its line numbers refer to the 2026-11-02 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-02

This [[adyen]] Balance Platform API Explorer snapshot documents `GET /paymentInstruments/{paymentInstrumentId}/authorisedCardUsers`, which returns authorized users for a card as legal-entity IDs linked to the specified payment instrument. The captured server is TEST `https://balanceplatform-api-test.adyen.com/bcl/v2`; the URL says `latest` while the server path identifies `v2`. The path identifies a payment instrument, and the response field identifies legal entities; neither is an account-holder or balance-account ID. See [[adyen-issuing]] for card-program resource context.

### Key takeaways · 2026-11-02

- The only listed request parameter is required string path `paymentInstrumentId`; its description cell is blank. The page lists no query parameters, request body, default, pagination or limit for this GET. [Raw: lines 9–17]
- The 200 response is labeled a successful operation. Its sole response-body field, `legalEntityIds`, is an optional array of strings described as the legal entity IDs of authorized card users linked to the specified payment instrument. The example contains two IDs, but that count and their values are illustrative, not a minimum or proof of a particular live card's users. [Raw: lines 19–27, 105–117]
- Listed failures are 401 unauthorized, 403 forbidden, 404 not found and 422 validation. The error-body fields are optional at the top level; required `invalidFields` children apply only within an included array item. The 403 example says a card partner is not yet allowed, the 404 example names a missing payment instrument, and the 422 example names no linked legal entity. These are sample error details, not universal rules for every request. [Raw: lines 30–103, 119–170]
- Readback of legal-entity IDs does not itself create or activate a card, verify the legal entities or account holder, approve an issuing capability, authorize a transaction, capture a payment, book funds or establish settlement. This endpoint has no response fields for those outcomes. [Raw: lines 5–27, 105–117]

### Detail locators · 2026-11-02

- Purpose, TEST v2 server and path ID: pinned raw lines 5–17.
- 200 body schema and successful example: lines 19–27, 105–117.
- Error headings, optional error-body fields and examples: lines 30–103, 119–170.

### Related · 2026-11-02

- [[adyen-issuing]] — issuing card and payment-instrument resource context.

## Raw Sources

- [[raw/adyen/api-explorer/balanceplatform/latest/get/paymentInstruments/(paymentInstrumentId)/authorisedCardUsers/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/balanceplatform/latest/get/paymentInstruments/(paymentInstrumentId)/authorisedCardUsers/2026-11-02|GET authorized card users — captured 2026-11-02]]
