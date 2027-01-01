---
title: "Adyen Terminal API: POST /diagnosis diagnosis request"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/terminal-api/latest/post/diagnosis"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/terminal-api/latest/post/diagnosis/2026-12-27.md"
  - "adyen/api-explorer/terminal-api/latest/post/diagnosis/2026-09-15.md"
tags: [adyen, terminal-api, diagnosis, point-of-interaction, api]
---

## Overview

The 2026-12-27 Terminal API Explorer describes POST /diagnosis for a target point of interaction (POI). It lists cloud test sync and async URLs under device-api-test.adyen.com/v1 and a local terminal IP address. The cloud URL version does not establish a numbered Terminal API protocol version (lines 5–19).

## Key takeaways

The request table marks all three properties optional. POIID identifies the POI system or terminal and refers to MessageHeader.POIID. HostDiagnosisFlag is a boolean indicating whether host diagnosis is required. AcquirerID is an array of strings present when requesting diagnosis of only those hosts. The reference specifies neither a flag default nor whether the entire body is required (lines 21–28).

The HTTP 200 response body requires Response and its Result, which can be Success, Failure or Partial. Although the table marks ErrorCondition optional, the description requires it for Failure or Partial. For Success it is absent or unused. The POI logs AdditionalResponse if present (lines 30–42).

Optional POIStatus requires GlobalStatus when present. Its values are OK, Busy, Maintenance and Unreachable. Component details depend on terminal equipment. The HostStatus array is optional. Every returned host object requires a string AcquirerID, while IsReachableFlag is optional (lines 43–53).

> [!warning] Contradiction
> Conflict between the dated POST /diagnosis schemas affects AcquirerID in both directions. The 2026-11-02 wiki summary correctly identified the integer request array (line 18) but recorded only that each host object requires AcquirerID, without specifying its type (line 20). The wiki’s comparison of the captures shows that on 2026-09-15 the optional request array contained integers (line 28) and each object in the optional HostStatus array required an integer AcquirerID (lines 51–53). On 2026-12-27 the request array contains strings (line 28) and each returned host object requires a string AcquirerID (lines 51–53).
>
> The 2026-11-02 wiki summary also overstated that HostDiagnosisFlag asks for host diagnosis (line 18). Both 2026-09-15 and 2026-12-27 describe an optional boolean indicating whether host diagnosis is required (line 27 in each). Presence alone does not establish an affirmative request. Neither capture gives a default. Server listings, host-selection conditions, requiredness markers, response rules and enums remain unchanged (both dates, lines 5–28 and 30–53). Neither capture establishes whether or when deployed systems changed or whether they accept both types.

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 API Explorer capture describes Terminal API `POST /diagnosis` as a Sale-to-POI diagnosis request for a target point of interaction (POI). It lists test cloud device sync and async URLs under `/v1/merchants/{merchantAccount}/devices/{deviceId}/` and a local terminal IP server. The `latest` page path and cloud `v1` transport URLs do not identify a numbered Terminal API protocol version. See [[adyen]] and [[adyen-terminal-api]].

### Key takeaways · 2026-09-15

- The request-body table marks `POIID`, `HostDiagnosisFlag`, and `AcquirerID` all **No**. `POIID` identifies a POI system or terminal for the Sale-to-POI protocol and refers to `MessageHeader.POIID`; `HostDiagnosisFlag` asks for host diagnosis; the integer `AcquirerID` array is present when requesting only those hosts. The page does not state a default for the flag, a body-level mandatory selector, or caller authentication requirements.
- Under `200 Success`, the response body requires a `Response` object with required `Result` (`Success`, `Failure`, or `Partial`). Its description says `ErrorCondition` is absent or unused for Success and must be present otherwise. Optional `AdditionalResponse` provides processing information for logging, without real-time involvement. HTTP 200 alone therefore does not establish `Response.Result: Success`.
- Optional `POIStatus` reports terminal-component availability; if present, its `GlobalStatus` is required and may be `OK`, `Busy`, `Maintenance`, or `Unreachable`. Its security, PED, card-reader and communication flags, printer status, and fraud-suspicion flag are conditional or optional as described in the raw table. The optional `HostStatus` array describes hosts; each host object requires `AcquirerID`, while `IsReachableFlag` is optional.
- This diagnosis contract reports request processing and observed terminal/host condition. It does not describe a payment authorization, capture, reversal, reconciliation, settlement, bank receipt, resource creation, asynchronous result correlation, retry window, or endpoint rate limit. The separate [[source-adyen-docs-point-of-sale-diagnostics-request-diagnosis|diagnosis guide]] adds operational examples and Mobile SDK behavior; those are separate website evidence, not fields supplied by this API Explorer page.

### Detail locators · 2026-09-15

- Purpose and listed cloud sync/async test and local servers: raw lines 5–19.
- Request-body field types, requiredness and host-selector condition: lines 21–28.
- HTTP 200 response envelope, Result and ErrorCondition semantics: lines 30–42.
- POI and host status fields, condition text and enums: lines 43–53.

### Related · 2026-09-15

- [[adyen]] — provider route.
- [[adyen-terminal-api]] — Terminal API concept.
- [[source-adyen-docs-point-of-sale-diagnostics-request-diagnosis]] — separate POS diagnosis guide with operational examples and Mobile SDK qualifications.

## Raw Sources

- [[raw/adyen/api-explorer/terminal-api/latest/post/diagnosis/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/terminal-api/latest/post/diagnosis/2026-09-15|POST /diagnosis API Explorer capture]]
