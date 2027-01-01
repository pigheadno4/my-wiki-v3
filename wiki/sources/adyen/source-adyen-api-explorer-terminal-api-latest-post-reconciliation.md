---
title: "Adyen Terminal API latest Reconciliation request"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/terminal-api/latest/post/reconciliation"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/terminal-api/latest/post/reconciliation/2026-12-27.md"
  - "adyen/api-explorer/terminal-api/latest/post/reconciliation/2026-09-15.md"
tags: [adyen, terminal-api, api-explorer, reconciliation, transaction-totals]
---

## Overview

The 2026-12-27 Adyen Terminal API latest POST /reconciliation reference describes reconciliation requested by the Sale System and processed by the POI System. It lists TEST cloud v1 sync and async endpoints and a local terminal IP placeholder. It specifies no numbered Terminal API schema version or caller credentials (lines 5–19, 30–34).

## Key takeaways

The request requires ReconciliationType. Optional AcquirerID is a string array allowed only for AcquirerReconciliation or AcquirerSynchronisation. Optional string POIReconciliationID is allowed only for PreviousReconciliation. SaleReconciliation is the fourth type (2026-12-27, lines 23–28).

The 200 response requires ReconciliationType, Response and Response.Result. ErrorCondition is marked optional, but the prose requires it for Failure or Partial and says it is absent or unused for Success. The optional string response POIReconciliationID is absent for AcquirerReconciliation (lines 30–44).

Optional TransactionTotals describes successful Sale-to-POI reconciliation. Each item requires PaymentInstrumentType and may include a string AcquirerID. Lines 50–54 describe identifiers sent on request without showing selectors in lines 23–28. Optional PaymentTotals carries a nonzero count and amount condition. Each included item requires TransactionType, TransactionCount and TransactionAmount (lines 45–59). Message success alone does not establish financial settlement.

> [!warning] Contradiction
> Conflict between the dated schemas affects four optional identifier fields. On 2026-09-15, request AcquirerID was an integer array and request POIReconciliationID was an integer (lines 27–28). Response POIReconciliationID and TransactionTotals[].AcquirerID were integers (lines 44 and 47). On 2026-12-27, request AcquirerID is a string array and the other three fields are strings (lines 27–28, 44 and 47). The November 2 wiki correctly described the September request types, but overstated PaymentTotals presence when both count and amount are nonzero. Both captures mark the array optional and give that condition without guaranteeing inclusion (2026-09-15 and 2026-12-27, lines 56–59). Both retain the same servers, enums, required markers, identifier conditions and message-result rules (lines 5–59 on each date). The schema change establishes no runtime migration date or integer compatibility policy.

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 API Explorer **Terminal API latest** `POST /reconciliation` snapshot describes a Reconciliation request from the Sale System and a response about a reconciliation transaction processed by the POI System. The listed cloud endpoints are TEST `/v1/merchants/{merchantAccount}/devices/{deviceId}/sync` and `/async`; local hosting is represented only by `<local-terminal-IP-address>`. The page does not pin a numbered Terminal API schema version. [[adyen]] [[adyen-terminal-api]]

### Key takeaways · 2026-09-15

- The request-body table requires `ReconciliationType`: `SaleReconciliation`, `AcquirerSynchronisation`, `AcquirerReconciliation`, or `PreviousReconciliation`. Optional `AcquirerID` is an integer array allowed only for the two Acquirer types. Optional integer `POIReconciliationID` is absent unless the type is `PreviousReconciliation`. The table does not define the actions or period transition performed by each type; see raw lines 23–28.
- The response-body table requires `Response`, its `Result` (`Success`, `Failure`, or `Partial`), and `ReconciliationType`. The prose says `ErrorCondition` is absent or unused for `Success` and must be present otherwise, while the table marks that field “No.” The `200 Success` heading therefore does not guarantee a successful message result. Optional response `POIReconciliationID` is absent for `AcquirerReconciliation`; see raw lines 30–44.
- Optional `TransactionTotals` is described as the Sale-to-POI reconciliation result if `Response.Result` is `Success`. Within each present item, `PaymentInstrumentType` is required; acquirer, host-period, card-brand, terminal, sale, operator, shift, totals-group, currency, and `PaymentTotals` fields are optional or conditional. The response describes `POIID`, `SaleID`, `OperatorID`, `ShiftNumber`, and `TotalsGroupID` as sent if requested, but the captured request-body table shows no corresponding selector fields. If a `PaymentTotals` item is present, its `TransactionType`, `TransactionCount`, and `TransactionAmount` are required; the `PaymentTotals` description says it is present if both count and amount are nonzero. See raw lines 45–59.
- This operation describes POI reconciliation processing and aggregate transaction totals. It provides no full Terminal API message envelope, caller credential or role, request correlation rule, session lifetime, timeout, retry or reversal procedure, asynchronous delivery contract, or evidence of payment authorization, capture, financial settlement, or bank receipt.

### Detail locators · 2026-09-15

- TEST cloud and local-hosting server labels: raw lines 10–19.
- Request types and conditional identifiers: raw lines 21–28.
- Response status and period ID: raw lines 30–44.
- Transaction totals, nested required properties, and conditional fields: raw lines 45–59.

### Related · 2026-09-15

- [[adyen-terminal-api]] — provider concept and reciprocal source route.

## Raw Sources

- [[raw/adyen/api-explorer/terminal-api/latest/post/reconciliation/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/terminal-api/latest/post/reconciliation/2026-09-15|Adyen API Explorer Reconciliation raw snapshot]]
