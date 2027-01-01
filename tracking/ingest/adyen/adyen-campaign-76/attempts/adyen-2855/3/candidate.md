---
title: "Adyen Management API: get merchant terminal settings"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/get/merchants/(merchantId)/terminalSettings"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/get/merchants/(merchantId)/terminalSettings/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/get/merchants/(merchantId)/terminalSettings/2026-11-07.md"
tags: [adyen, management-api, point-of-sale, terminal-settings]
---

## Overview

The December 27, 2026 Management API reference lists GET /merchants/{merchantId}/terminalSettings on the TEST v3 server. It reads merchant account settings that apply unless a store or individual terminal overrides them. The caller supplies the required string merchantId in the path. No query parameter or request body is listed (lines 5–31).

## Key takeaways

The API credential needs Management API—Terminal settings read or read and write. Sensitive settings additionally require Management API—Terminal settings Advanced read and write. Live rate limits are mentioned without figures (lines 9–22).

A 200 response describes optional settings groups. SIM status is available only at terminal level on cellular-capable models. Hardware settings cover accessibility, maintenance and sound. Android uses normal volume for all three sound categories (lines 33–65). See lines 104–125 for screen locking, payment choices and receipt formatting, and lines 154–161 for tipping and standalone controls.

Enabling DCC entails receipt and terms obligations. Contact Adyen before the first contactless-currency change for a compliance check. Adyen warns the reader of full liability for losses from fraudulent or duplicate unreferenced refunds without allocating liability between merchant and platform (lines 47–48, 115, 147).

Lines 162–213 cover offline configuration, surcharge and Wi-Fi requirements. A 204 means success without content. Errors appear at lines 220–317. The example at lines 319–417 establishes neither device application nor payment success.

> [!info] Documentation changes
> The November 7, 2026 wiki summary overstated liability by extending the warning to unreferenced refunds generally. Both the 2026-11-07 capture at line 134 and the 2026-12-27 capture at line 147 warn the reader of full liability for losses resulting from fraudulent or duplicate unreferenced refunds. Neither allocates liability between merchant and platform. Adyen recommends an unreferenced refund limit and a refund delay.
>
> Both captures retain the merchant GET, TEST v3 server, lower-level overrides, credential roles, live rate-limit notice and required merchantId (lines 5–31 in each). The December 27 response table adds a second-slot third-party SIM APN, accessibility controls, a maintenance interval and sound settings (November 7 lines 41–45, 53–56 and December 27 lines 41–46, 54–65). It adds screenLockEnabled and clarifies when a PIN is required after inactivity. November described screenLockPin after a timeout without specifying that switch (November 7 lines 95–99 and December 27 lines 104–109). Neither description establishes an explicit Cancel action.
>
> December adds a preferred alternative payment method button and receipt header styles (November 7 lines 104–112 and December 27 lines 114–125). It adds optional skipping of Adyen app tip confirmation only when your own app that handles tipping is installed on the same terminal, together with standalone reference and payment-button controls (November 7 lines 135–145 and December 27 lines 148–162). These are optional response fields. The remaining success and error definitions and the illustrative JSON are unchanged (November 7 lines 199–400 and December 27 lines 216–417). The additions establish documentation changes without dating deployment or proving availability for any merchant or terminal.

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

This 2026-11-07 snapshot of the Management API `latest` reference describes `GET /merchants/{merchantId}/terminalSettings` on the listed TEST `/v3` server. It reads settings configured for the merchant account; those settings apply to its terminals unless overridden at store or individual-terminal level. This configuration read is distinct from on-device application and payment execution. See [[adyen]] and [[adyen-terminal-management]].

### Key takeaways · 2026-11-07

- `merchantId` is the required path parameter and identifies a merchant account. The capture lists no query parameter or request body. The API credential needs Terminal settings read or read and write; sensitive settings additionally need Terminal settings Advanced read and write. Live requests are rate limited, without a numerical limit stated here.
- `200` means the request succeeded and describes optional settings groups including receipts, connectivity, gratuities, hardware, Terminal API notification URLs and shared key, payment, refunds, standalone, store-and-forward, surcharge, and Wi-Fi. Do not assume any particular group appears or that example values are defaults. `204` is success with no content.
- Consequential field qualifications remain in the response table: DCC enablement carries receipt and terms responsibilities; first contactless-currency change requires contacting Adyen for a compliance check; unreferenced refunds carry loss liability; store-and-forward prose names `maxAmount`, `maxPayments`, and `supportedCardTypes` configuration. These are field descriptions in a GET response, not this GET's required inputs or proof of feature activation.
- Documented failures are `400` request problem, `401` authentication required, `403` insufficient permission, `422` validation error, and `500` server processing error. A readback establishes the documented configuration response at capture scope, not device propagation, current Live eligibility, compliance, authorization, capture, or settlement.

### Detail locators · 2026-11-07

- Purpose, roles, Live rate-limit notice, TEST server, and merchant path ID: pinned raw lines 5–29.
- `200` optional response schema and feature-specific conditions, units, defaults, nested required properties: pinned raw lines 31–196. In particular inspect lines 47–56, 70–77, 103–105, 134–163, and 145–155 before using those features.
- `204` and error response shapes: pinned raw lines 199–300. The `200` JSON at lines 302–399 is illustrative.

### Related · 2026-11-07

- [[adyen-terminal-management]] — fleet configuration concept and related task references.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/get/merchants/(merchantId)/terminalSettings/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/get/merchants/(merchantId)/terminalSettings/2026-11-07|2026-11-07 pinned GET merchant terminal settings reference]]
