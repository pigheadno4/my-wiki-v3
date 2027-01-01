---
title: "Adyen Terminal API POST /storedvalue — StoredValue Request"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/terminal-api/latest/post/storedvalue"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/terminal-api/latest/post/storedvalue/2026-12-27.md"
  - "adyen/api-explorer/terminal-api/latest/post/storedvalue/2026-09-15.md"
tags: [adyen, terminal-api, api-explorer, stored-value]
---

## Overview

The December 27, 2026 Terminal API Explorer describes POST /storedvalue for stored-value transactions processed by the POI system. The latest reference lists cloud test v1 sync and async routes and a local terminal IP. It specifies neither a numbered Terminal API schema version nor authentication requirements (lines 5–19, 68–72).

## Key takeaways

The request table requires SaleData and the StoredValueData array. SaleData.SaleTransactionID requires TransactionID and TimeStamp. Each item requires StoredValueTransactionType, with Reserve, Activate, Load, Unload, Reverse or Duplicate as options (lines 23–45).

Optional StoredValueAccountID requires StoredValueAccountType, EntryMode, IdentificationType and StoredValueID when supplied. The item-level provider condition covers multiple providers on the POI with no account ID. The nested provider condition applies when ProductCode cannot identify the provider host (lines 44–53).

The HTTP 200 response schema requires Response, SaleData and POIData. Check Response.Result. Failure and Partial require ErrorCondition despite its optional field marker. For Success it is absent or unused (lines 68–87, 98–101).

The optional StoredValueResult array describes one entry per item loaded or activated for Success or Partial. Optional account status requires StoredValueAccountID when present. CurrentBalance is optional and supplied only if relevant and known. Receipt content depends on output format (lines 103–124).

> [!warning] Contradiction
> Conflict between the dated schemas affects seven optional fields. On 2026-09-15 the request listed StoredValueData[].StoredValueAccountID.ExpiryDate, StoredValueData[].OriginalPOITransaction.AcquirerID, StoredValueData[].ProductCode and StoredValueData[].EanUpc as integers (lines 50, 60, 63–64). On 2026-12-27 all four are strings (lines 50, 60, 63–64). The response likewise changed POIData.POIReconciliationID, StoredValueResult[].ProductCode and StoredValueResult[].EanUpc from integers on 2026-09-15 (lines 102, 105–106) to strings on 2026-12-27 (lines 102, 105–106). Both retain MMYY and EMV expiry precedence over Track2, the success condition for reconciliation ID and the copy descriptions for result product codes. The operation, server forms, required markers, enums and result conditions otherwise agree (2026-09-15 and 2026-12-27, lines 5–124). The November 2 wiki summary grouped provider identity with optional fields too broadly. Both captures distinguish the item-level provider condition when the POI manages multiple providers and the account ID is absent from the nested condition when ProductCode is insufficient (2026-09-15 and 2026-12-27, lines 44–48). The schema changes establish no runtime conversion, rejection rule or deployment date.

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Captured API Explorer contract for `POST /storedvalue`, a Terminal API request carrying information for a stored-value transaction. The request can specify `Reserve`, `Activate`, `Load`, `Unload`, `Reverse`, or `Duplicate`; the page does not describe these as interchangeable with a payment reversal. The URL uses `latest` and does not pin a numbered Terminal API schema version. [[adyen]] [[adyen-terminal-api]]

### Key takeaways · 2026-09-15

- The captured server forms are cloud test `/sync` and `/async` routes at `device-api-test.adyen.com/v1/merchants/{merchantAccount}/devices/{deviceId}`, plus a local terminal IP. This operation page does not identify the caller, session, authentication method, or a message header. The `SaleData` and `OriginalPOITransaction` field descriptions mention Sale System and NEXO Sale-to-POI identities, but do not supply a complete header contract. See raw lines 10–19, 26–32, 54–62.
- Request `SaleData` and `StoredValueData` are required. `SaleData.SaleTransactionID` requires `TransactionID` and `TimeStamp`. Each `StoredValueData` item requires `StoredValueTransactionType`; `StoredValueAccountID` is optional, but when present it requires `StoredValueAccountType`, `EntryMode`, `IdentificationType`, and `StoredValueID`. Provider identity, original POI transaction reference, item amount, and currency are conditional/optional in this table. See raw lines 23–66 for all nested fields and enum values.
- The `200 Success` response body requires `Response`, `SaleData`, and `POIData`. `Response.Result` can be `Success`, `Failure`, or `Partial`; non-success requires `ErrorCondition`. `POIData.POITransactionID` requires its own transaction ID and timestamp. `StoredValueResult` is optional, and described for successful or partial loading/activation with one entry per requested stored-value item loaded or activated. Its account status and `CurrentBalance` are optional; balance is supplied only if relevant and known. Receipts are also optional. See raw lines 68–124. HTTP 200 alone does not prove a successful stored-value operation or a known balance.

### Detail locators · 2026-09-15

- Test cloud and local route forms: raw lines 10–19.
- Sale reference, required sale transaction identity, optional token/order/acquirer fields: raw lines 23–42.
- Stored-value transaction types, account ID conditions, optional original POI reference, amount and currency: raw lines 43–66.
- Message result/error, separate POI transaction identity, optional reconciliation ID, stored-value results/account status and receipt output: raw lines 68–124. The `POIReconciliationID` condition says only `If Result is Success`; this is not settlement or bank receipt evidence.

### Related · 2026-09-15

- [[adyen-terminal-api]] — provider concept and integration context.

## Raw Sources

- [[raw/adyen/api-explorer/terminal-api/latest/post/storedvalue/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/terminal-api/latest/post/storedvalue/2026-09-15|POST /storedvalue captured API Explorer page]]
