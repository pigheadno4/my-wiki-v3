---
title: "Adyen Management API: get terminal settings"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/get/terminals/(terminalId)/terminalSettings"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/get/terminals/(terminalId)/terminalSettings/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/get/terminals/(terminalId)/terminalSettings/2026-11-07.md"
tags: [adyen, management-api, point-of-sale, terminal-management, terminal-settings]
---

## Overview

The December 27, 2026 Adyen Management API v3 TEST reference documents GET /terminals/{terminalId}/terminalSettings. It reads the configured settings of one payment terminal by required string terminalId. A 200 confirms the read succeeded. It does not establish that the terminal applied the settings or can process payments (lines 5–34, 185–188).

## Key takeaways

Your API credential needs Management API—Terminal settings read or Management API—Terminal settings read and write. Sensitive settings additionally require Management API—Terminal settings Advanced read and write. Live requests are rate-limited (lines 9–22).

Top-level response fields are optional. Each surcharge configuration requires brand and currencies. Each Wi-Fi profile requires authType, bssType, ssid and wsec. Despite the optional table marker, Android requires hiddenSsid to be specified, which can mean false (lines 36–213, 397).

Contact Adyen before your first contactless currency update for a compliance check. You are fully liable for losses from fraudulent or duplicate unreferenced refunds. Adyen recommends a limit and delay (lines 115, 147).

Skip the Adyen payment app’s tip confirmation only if your own tipping app is installed on the same terminal. Set skipTipConfirmationOnTerminal to false if your app is absent (line 154). Store-and-forward requires maxAmount, maxPayments and supportedCardTypes to be configured or inherited (lines 162–172).

> [!info] Documentation changes
> The November 7, 2026 wiki incorrectly assigned full liability to the merchant. Both captures address you directly and limit this warning to losses from fraudulent or duplicate unreferenced refunds (2026-11-07 line 134, 2026-12-27 line 147). The earlier wiki also omitted the Android exception to the optional hiddenSsid marker. Both descriptions require the field on Android without requiring true (2026-11-07 lines 172–192, 380, 2026-12-27 lines 189–209, 397). Both require contacting Adyen before the first contactless currency update (2026-11-07 line 105, 2026-12-27 line 115).
>
> The v3 TEST GET, credential roles, live rate-limit notice and required terminalId stayed the same (both dates lines 5–34). Compared with 2026-11-07 lines 41–56, 95–112 and 135–145, the 2026-12-27 response adds second-SIM APN, accessibility, maintenance interval, sound volume, screen locking, preferred alternative payment method, receipt header formatting, tip confirmation and standalone reference and button settings (lines 41–65, 104–125, 148–162). The PIN description changes from timeout to inactivity and the new flag clarifies when a PIN is needed. Neither capture equates inactivity with an explicit cancellation (2026-11-07 lines 98, 115, 123, 170–171, 2026-12-27 lines 107–108, 128, 136, 187–188). Error tables and the success example are unchanged (2026-11-07 lines 199–428, 2026-12-27 lines 216–445). These documentation changes establish no rollout date or device state.

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

This captured [[adyen]] Management API `latest` reference documents `GET /terminals/{terminalId}/terminalSettings` on the v3 test server. It returns settings configured for the payment terminal identified by required path `terminalId`. It is a settings read, not a terminal action or payment operation. See [[adyen-terminal-management]].

### Key takeaways · 2026-11-07

- The API credential needs either `Management API—Terminal settings read` or `Management API—Terminal settings read and write`. Sensitive terminal settings additionally require `Management API—Terminal settings Advanced read and write`. Live requests are subject to rate limits.
- A `200` response says the request succeeded. The response table marks its top-level settings groups optional, including receipts, connectivity, payment, refunds, offline processing, hardware, and Wi-Fi. Nested required cells, such as surcharge configuration and Wi-Fi profile fields, do not make their optional parents mandatory.
- Material setting qualifications in the response schema include terminal-level, cellular-model-only SIM status; a contactless-currency change that requires contacting Adyen for a compliance check first; full merchant liability for losses from fraudulent or duplicate unreferenced refunds; and the store-and-forward trio of `maxAmount`, `maxPayments`, and `supportedCardTypes` that must be configured locally or inherited. These are configuration descriptions, not evidence that a particular terminal is online, has applied changes, or can process payments.

### Detail locators · 2026-11-07

- `## Parameters` → `### Path parameters`: required terminal ID; no query or request body is listed.
- `## Responses` → `200 Success` response table: optional groups and detailed field semantics, limits, defaults, and conditional notes. Inspect `connectivity`, `hardware`, `payment`, `refunds`, `storeAndForward`, `surcharge`, and `wifiProfiles` as relevant.
- `## Responses` → `400`, `401`, `403`, `422`, and `500` error tables.
- `## Response examples` → `200 Success`: illustrative settings only; it does not establish that all groups are always returned or describe live device state.

### Related · 2026-11-07

- [[adyen]]
- [[adyen-terminal-management]]

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/get/terminals/(terminalId)/terminalSettings/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/get/terminals/(terminalId)/terminalSettings/2026-11-07|Management API terminal settings GET, captured 2026-11-07]]
