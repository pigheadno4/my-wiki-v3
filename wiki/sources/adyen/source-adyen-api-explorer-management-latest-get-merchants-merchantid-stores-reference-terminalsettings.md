---
title: "Adyen Management API: Get store terminal settings"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/get/merchants/(merchantId)/stores/(reference)/terminalSettings"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/get/merchants/(merchantId)/stores/(reference)/terminalSettings/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/get/merchants/(merchantId)/stores/(reference)/terminalSettings/2026-11-07.md"
tags: [adyen, management-api, point-of-sale, terminal-settings, stores]
---

## Overview

The 2026-12-27 Management API reference documents GET /merchants/{merchantId}/stores/{reference}/terminalSettings on the listed v3 TEST server. The caller reads settings configured for a store using the required merchant account ID and store reference. Individual terminal settings can override store values. Live requests are rate-limited (lines 5–30).

## Key takeaways

The API credential needs Management API—Terminal settings read or Terminal settings read and write. Sensitive settings additionally require Terminal settings Advanced read and write (lines 9–17).

A 200 indicates a successful read with optional settings groups. A 204 indicates successful processing without additional content. Neither establishes device application or payment readiness (lines 32–44, 217–218). SIM status is available only at terminal level on cellular-capable models (line 44).

Enabling DCC carries receipt and terms obligations. Contact Adyen for a compliance check before first changing contactless currency (lines 49, 116). Adyen warns that you are fully liable for losses from fraudulent or duplicate unreferenced refunds and recommends an unreferenced refund limit and a refund delay. The warning does not allocate liability between merchant and platform (line 148).

Store-and-forward requires maxAmount, maxPayments and supportedCardTypes to be configured or inherited. For nested surcharge and Wi-Fi requirements, including mandatory hiddenSsid on Android, see lines 163–183 and 190–214. Error definitions appear at lines 221–318 and the illustrative response at lines 320–416.

> [!info] Documentation changes
> The 2026-11-07 wiki summary described optional store settings readback too broadly. Both captures restrict receiving or updating connectivity.simcardStatus to terminal level on cellular-capable models (2026-11-07 line 43, 2026-12-27 line 44). The earlier wiki list of required Wi-Fi fields also omitted the Android exception. Both tables mark hiddenSsid optional generally but explicitly require it on Android terminals (2026-11-07 lines 173–193, 2026-12-27 lines 190–210).
>
> The 2026-11-07 wiki summary referred broadly to liability for unreferenced refunds. Both captures warn the reader of full liability specifically for losses from fraudulent or duplicate unreferenced refunds. Neither assigns those losses exclusively to the merchant or specifies how liability is divided between merchant and platform (2026-11-07 line 135, 2026-12-27 line 148).
>
> The operation, roles, TEST server, path parameters and live rate-limit notice remain unchanged (both dates, lines 5–35). Compared with 2026-11-07 lines 42–57, 96–113 and 136–146, the 2026-12-27 response schema adds a second-SIM APN, accessibility, maintenance interval, sound volumes, screen-lock controls, a preferred alternative payment method, receipt header styles, tip-confirmation control and standalone reference and display settings (lines 42–66, 105–126 and 149–163). November described the screen PIN after a timeout. December specifies inactivity and requires PIN entry only when screen locking is enabled and a PIN is set (2026-11-07 line 99, 2026-12-27 lines 108–109). The status definitions and example remain unchanged (2026-11-07 lines 200–399, 2026-12-27 lines 217–416). These documentation changes establish no rollout date or device behavior for a particular store.

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

This captured Management API `latest` reference documents `GET /merchants/{merchantId}/stores/{reference}/terminalSettings` on the listed TEST `https://management-test.adyen.com/v3` server. It reads settings configured for the store identified by merchant-account ID and store reference. Those settings apply to terminals under the store unless an individual terminal has different values. See [[adyen]] and [[adyen-terminal-management]].

### Key takeaways · 2026-11-07

- Both `merchantId` and `reference` are required path parameters; the latter is the store reference. The API credential needs Terminal settings read or read and write. Reading sensitive settings additionally needs Terminal settings Advanced read and write.
- Live requests are subject to rate limits. A `200` means the read succeeded and may include the optional settings groups; `204` means successful processing with no additional content. Neither response proves that a physical terminal has applied a setting, can transact, or that a payment succeeded.
- Consequential field qualifications include DCC receipt obligations when enabled, the liability warning for unreferenced refunds, a prior Adyen compliance check before first changing contactless currency, and the requirement for store-and-forward `maxAmount`, `maxPayments`, and `supportedCardTypes` to be configured locally or inherited. These are settings descriptions in the response schema, not proof of current eligibility or payment behavior.

### Detail locators · 2026-11-07

- Endpoint purpose, roles, Live rate-limit notice, TEST server and required path IDs: raw lines 5–30.
- Optional response groups and nested fields, including receipt, connectivity, gratuities, offline, payment, refund, surcharge, store-and-forward, Wi-Fi and terminal instructions: raw lines 37–197. Nested `surcharge.configurations` entries mark `brand` and `currencies` required; Wi-Fi profile entries mark `authType`, `bssType`, `ssid`, and `wsec` required, while their parent response groups remain optional.
- `200`/`204` and 400, 401, 403, 422 and 500 response definitions: raw lines 32–35 and 200–301. The illustrative `200` response is at lines 303–398.

### Related · 2026-11-07

- [[adyen-terminal-management]] — terminal fleet configuration and scope.
- [[adyen-pos-store-management]] — store identity and administration.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/get/merchants/(merchantId)/stores/(reference)/terminalSettings/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/get/merchants/(merchantId)/stores/(reference)/terminalSettings/2026-11-07|Pinned Management API store terminal settings GET (2026-11-07)]]
