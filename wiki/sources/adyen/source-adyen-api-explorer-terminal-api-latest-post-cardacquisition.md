---
title: "Terminal API CardAcquisition request and response | Adyen API Explorer"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/terminal-api/latest/post/cardacquisition"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/terminal-api/latest/post/cardacquisition/2026-12-27.md"
  - "adyen/api-explorer/terminal-api/latest/post/cardacquisition/2026-09-15.md"
tags: [adyen, terminal-api, card-acquisition, api-explorer, point-of-sale]
---

## Overview

The 2026-12-27 Terminal API Explorer reference describes POST /cardacquisition. The POI reads and processes payment or loyalty card information entered by the customer. A later payment or loyalty message pair usually references the acquisition. The servers listed are cloud Device API v1 test sync and async routes and a local terminal IP placeholder. The reference specifies no Terminal API protocol version or authentication method (lines 5–19, 56–58).

## Key takeaways

The request table requires SaleData.SaleTransactionID with TransactionID and TimeStamp, plus CardAcquisitionTransaction. Its optional TotalAmount allows contactless processing. The Login Request assigns the default SaleData.SaleTerminalData.TotalsGroupID (2026-12-27, lines 23–52).

The 200 response requires Response.Result, SaleData.SaleTransactionID and POIData.POITransactionID. Both transaction identifiers require TransactionID and TimeStamp. Despite its optional row marker, ErrorCondition must be present for Failure or Partial and is absent or unused for Success. Acquisition success does not establish payment authorization (lines 7, 54–88).

Optional PaymentInstrumentData requires PaymentInstrumentType when supplied. PaymentAccountRef cannot be used for payment. The wiki finds a path discrepancy for cashier application or brand selection. The description requires CardAcquisitionRequest.ForceCustomerSelectionFlag to be false, while the request table places the flag under CardAcquisitionTransaction (lines 43–49, 89–101). Conditional check, stored-value and loyalty fields appear in lines 102–131.

> [!warning] Contradiction
> Conflict between the documented response types. On 2026-09-15, lines 88, 98, 111–113 and 121 typed six optional fields as integer. On 2026-12-27, lines 88, 98, 111–113 and 121 type them as string. They are POIData.POIReconciliationID and, under PaymentInstrumentData, CardData.CardCountryCode, MobileData.MobileCountryCode, MobileData.MobileNetworkCode, MobileData.MaskedMSISDN and StoredValueAccountID.ExpiryDate. Their descriptions and presence conditions are unchanged. The 2026-11-02 wiki summary overstated the absence of retry and expiry guidance. Both captures at lines 48 and 121 advise avoiding retries on a faulty reader when the Sale System knows entry modes do not work and specify MMYY card expiry with EMV expiry taking precedence over Track2. Neither defines a general acquisition retry procedure or acquisition lifetime. The operation, servers, request, response requirements and enums otherwise agree (2026-09-15 and 2026-12-27, lines 5–131). The schema differences do not establish when or whether runtime serialization changed.

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 API Explorer snapshot describes a POST `/cardacquisition` CardAcquisition message pair: the Sale System asks the POI to read and analyse payment or loyalty card information, usually before a separate payment or loyalty message pair refers to it. It lists test cloud Device API `/v1/merchants/{merchantAccount}/devices/{deviceId}/sync` and `/async` server addresses and a local terminal-IP placeholder. The `latest` URL is a moving documentation label; this captured page does not identify a Terminal API protocol version, message-header fields, production endpoint, authentication method, or a complete HTTP envelope.

### Key takeaways · 2026-09-15

- The request-body table marks `SaleData` and `CardAcquisitionTransaction` required. Within `SaleData`, `SaleTransactionID.TransactionID` and `TimeStamp` are required; `TransactionID` identifies the Sale or POI transaction, and the timestamp supports uniqueness. The optional `CardAcquisitionTransaction.TotalAmount` allows contactless-card processing. Optional selectors include allowed payment/loyalty brands, loyalty handling, entry modes, customer selection, payment type, and a token request type. These are body-table requirements, not a complete top-level message schema.
- The 200 response table marks `Response`, `SaleData`, and `POIData` required, including `Response.Result`, `SaleData.SaleTransactionID`, and `POIData.POITransactionID` with their nested transaction IDs and timestamps. `Result` may be `Success`, `Failure`, or `Partial`. On non-success, the `Response` description says `ErrorCondition` must be present; on success it is absent or unused. `AdditionalResponse` is optional processing/logging detail. An HTTP 200 section and a successful acquisition result do not establish a subsequent payment authorization, capture, reconciliation, settlement, or bank receipt.
- Optional `PaymentBrand`, `PaymentInstrumentData`, and `LoyaltyAccount` data may appear. `PaymentInstrumentData.CardData.PaymentBrand` can support cashier selection among applications or co-brands; for that case the description says `CardAcquisitionRequest.ForceCustomerSelectionFlag` must be `False`. The page also describes masked PAN, PAR, tokens, and CMS-protected card data, but does not supply a blanket promise that any particular identifier is returned or usable for payment.
- The page gives no service-ID or request-header correlation rule, async delivery/result workflow, timeout, retry/reversal, cancellation, expiry, or deprecation rule. Consult separate Terminal API flow guidance for those behaviors; do not infer them from the two listed cloud transport paths or this body schema.

### Detail locators · 2026-09-15

- Operation purpose and captured server addresses: raw lines 5–19.
- Request body, parent and nested required fields, optional selectors, and contactless amount: raw lines 21–52.
- Response result, error and Sale/POI transaction identities: raw lines 54–88.
- Optional brand and payment-instrument data, sensitive-data protection, and loyalty-account fields: raw lines 89–131.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-terminal-api]] — Terminal API concept and integration boundaries.
- [[source-adyen-docs-point-of-sale-card-acquisition]] — separate Adyen POS flow guide for later payment referencing and abort/cancellation; its behavior is not supplied by this API Explorer page.

## Raw Sources

- [[raw/adyen/api-explorer/terminal-api/latest/post/cardacquisition/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/terminal-api/latest/post/cardacquisition/2026-09-15|Adyen API Explorer CardAcquisition request/response (2026-09-15 snapshot)]]
