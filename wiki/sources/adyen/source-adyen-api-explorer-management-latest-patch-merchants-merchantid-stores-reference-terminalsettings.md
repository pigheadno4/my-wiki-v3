---
title: "Adyen Management API: update store terminal settings"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/patch/merchants/(merchantId)/stores/(reference)/terminalSettings"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/stores/(reference)/terminalSettings/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/stores/(reference)/terminalSettings/2026-11-07.md"
tags: [adyen, management-api, terminal-settings, point-of-sale]
---

## Overview

The December 27, 2026 Management API v3 TEST reference documents PATCH /merchants/{merchantId}/stores/{reference}/terminalSettings. Both path strings are required. Store settings apply unless individual terminals have different values. Your API credential needs Management API—Terminal settings read and write, plus Management API—Terminal settings Advanced read and write for sensitive settings. Live rate limits apply (lines 5–34).

## Key takeaways

Include the full containing object to change a parameter. To restore inheritance, include that object and empty or omit the parameter. Omitted objects remain unchanged (lines 9–13).

Request and 200 response settings are optional at the top level. Each surcharge configuration requires brand and currencies. Wi-Fi profiles require authType, bssType, ssid and wsec. Android also requires hiddenSsid despite its optional marker. Store-and-forward requires maxAmount, maxPayments and supportedCardTypes directly or by inheritance (lines 163–214, 435–486).

You can update or receive connectivity.simcardStatus only at terminal level and only on models supporting cellular connectivity (lines 44, 316).

Contact Adyen before first changing payment.contactlessCurrency for a compliance check. Enabling DCC makes you responsible for receipt requirements and terms. You are fully liable for losses from fraudulent or duplicate unreferenced refunds. Adyen recommends a refund limit and delay (lines 49, 116, 148).

Set skipTipConfirmationOnTerminal to true only if your own tipping app is installed on the same terminal. If absent, set it to false (line 155).

> [!warning] Contradiction
> Conflict between the November 7, 2026 wiki summary and its evidence concerns the scope of optional fields. The wiki described the 200 response too broadly and missed the Android exception. On both November 7, 2026 (lines 159–163, 173–193, 414–418, 428–448) and December 27, 2026 (lines 176–180, 190–210, 448–452, 462–482), top-level settings are optional, but each surcharge configuration requires brand and currencies and each Wi-Fi profile requires authType, bssType, ssid and wsec. Both tables mark hiddenSsid optional while the description requires its presence on Android without requiring true. The November wiki also abbreviated the liability warning. Both captures tell you that you are fully liable for losses from fraudulent or duplicate unreferenced refunds (November lines 135, 390 and December lines 148, 420).
>
> The operation, credential roles, TEST v3 server, live rate-limit notice, terminal overrides and inheritance rules stayed the same (both dates, lines 5–34). Both captures restrict updating or receiving connectivity.simcardStatus to terminal level on cellular-capable models (November lines 43, 298 and December lines 44, 316).
>
> December adds optional second-SIM APN, accessibility, maintenance interval and volume settings to the request and 200 response tables. The maintenance interval defaults to 180 minutes and ranges from 15 to 720 minutes. Android uses normal volume for contactless and error sounds as well (November lines 42–57, 297–312 and December lines 42–66, 314–338).
>
> November described screenLockPin as unlocking the screen after a timeout. December adds screenLockEnabled and requires a passcode after inactivity only when the flag is true and a PIN is set. Display sleep remains separate. Neither description establishes an explicit Cancel action (November lines 96–100, 171–172, 351–355, 426–427 and December lines 105–110, 188–189, 377–382, 460–461).
>
> December also adds a preferred alternative payment method button, receipt header formatting, tip-confirmation control and standalone reference and display settings. To skip the Adyen payment app’s tip confirmation, set skipTipConfirmationOnTerminal to true only if your own tipping app is installed on the same terminal. Set it to false if your app is absent (November lines 105–113, 136–145, 360–368, 391–400 and December lines 115–126, 149–162, 387–398, 421–434).
>
> The Wi-Fi examples and response status meanings remain unchanged (November lines 199–294, 455–556, 558–787 and December lines 216–311, 489–590, 592–821). The examples omit hiddenSsid without overriding the Android requirement. Newly documented fields establish no rollout date, live eligibility or device outcome.

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

This captured Management API `PATCH /merchants/{merchantId}/stores/{reference}/terminalSettings` reference updates terminal settings for a store. The settings apply to its terminals except where an individual terminal has different values. It identifies the merchant account by `merchantId` and store by its `reference`; the listed server is the TEST `/v3` endpoint. This is configuration, not a payment request. [[adyen]] [[adyen-terminal-management]]

### Key takeaways · 2026-11-07

- Include the full object containing a parameter to change it. An omitted object is not updated. To restore an inherited value from a higher level, include its full containing object and set that parameter empty or omit it. This is a store-level update subject to terminal-level overrides.
- The API credential needs `Management API—Terminal settings read and write`; sensitive settings additionally need `Management API—Terminal settings Advanced read and write`. Live requests are subject to rate limits.
- The request body table marks top-level settings objects optional. Nested `Yes` fields are required within their relevant objects, such as surcharge configuration `brand` and `currencies`, and Wi-Fi profile `authType`, `bssType`, `ssid`, and `wsec`. The store-and-forward `maxAmount`, `maxPayments`, and `supportedCardTypes` must be configured in the request or inherited from a higher level.
- Important operational cautions in the schema: contact Adyen before first changing `payment.contactlessCurrency` for a compliance check; enabling DCC carries receipt and terms obligations; unreferenced refunds carry fraud and duplicate-loss liability. The SIM status setting can be updated and received only at supported terminal level, despite its presence in this shared schema.
- `200` returns a terminal-settings body with optional fields; `204` succeeds without additional content. Neither response alone proves the configuration is effective on a particular device, that a transaction succeeded, or current live eligibility. The captured page lists 400, 401, 403, 422, and 500 errors.

### Detail locators · 2026-11-07

- Raw lines 5–34: purpose, inheritance/change semantics, roles, live rate-limit note, TEST server, and path parameters.
- Raw lines 37–197: request body fields, conditional requirements, defaults, limits, units, and cautions; lines 199–286: Wi-Fi request examples.
- Raw lines 287–452: 200 response schema; lines 455–556: 204 and error responses; lines 558–786: illustrative 200 responses.

### Related · 2026-11-07

- [[adyen]]
- [[adyen-terminal-management]]
- [[adyen-pos-store-management]]

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/stores/(reference)/terminalSettings/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/stores/(reference)/terminalSettings/2026-11-07|Captured Management API PATCH store terminal settings reference]]
