---
title: "Adyen Management API: get store terminal settings by store ID"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/get/stores/(storeId)/terminalSettings"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/get/stores/(storeId)/terminalSettings/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/get/stores/(storeId)/terminalSettings/2026-11-07.md"
tags: [adyen, management-api, point-of-sale, terminal-settings]
---

## Overview

The 2026-12-27 Management API reference lists GET /stores/{storeId}/terminalSettings on the TEST v3 server. It reads the identified store’s configuration. Individual terminal settings can override store values. The required string storeId is the only listed parameter. No request body is shown. The API credential needs Terminal settings read or read and write, plus Terminal settings Advanced read and write for sensitive settings. Live rate limits are referenced without figures (lines 5–29).

## Key takeaways

The 200 response has optional top-level settings. Despite its listing, connectivity.simcardStatus can be received or updated only at terminal level on cellular-capable models (lines 33–43). Each surcharge configuration requires brand and currencies. Each Wi-Fi profile requires authType, bssType, ssid and wsec. Android also requires hiddenSsid despite its optional marker, without requiring true (lines 173–180, 189–209).

You are fully liable for losses from fraudulent or duplicate unreferenced refunds. Adyen recommends a limit and delay. Set skipTipConfirmationOnTerminal to true only if your own tipping app is installed on that terminal, and to false if absent (lines 143–154). Store-and-forward requires configured or inherited maxAmount, maxPayments and supportedCardTypes (lines 162–172). Error schemas appear at lines 216–313. The example at lines 315–437 establishes neither defaults nor device application.

> [!info] Documentation changes
> The 2026-11-07 wiki’s broad description of optional connectivity and Wi-Fi settings omitted two limits already present in that capture. Both references restrict receiving or updating connectivity.simcardStatus to terminal level on cellular-capable models and require hiddenSsid for Android Wi-Fi profiles despite the optional marker (2026-11-07 lines 41–42, 172–192 and 2026-12-27 lines 41–43, 189–209). The November wiki’s shorthand about refund liability also needs precision. Both captures tell you that you are fully liable for losses from fraudulent or duplicate unreferenced refunds (2026-11-07 line 134 and 2026-12-27 line 147).
>
> December expands the optional 200 schema with a second-SIM APN, accessibility, maintenance interval and sound controls (2026-11-07 lines 41–45, 53–56 and 2026-12-27 lines 41–46, 54–65). November described screenLockPin after a timeout. December describes inactivity and adds screenLockEnabled, requiring entry only when true with a PIN set (2026-11-07 lines 95–99 and 2026-12-27 lines 104–109). December also adds a preferred alternative payment method, receipt header formats, conditional skipping of Adyen app tip confirmation and standalone reference and payment-button settings (2026-11-07 lines 104–112, 135–145 and 2026-12-27 lines 114–125, 148–162). The request, roles, error schemas and illustrative response remain unchanged (both dates lines 5–34, 2026-11-07 lines 199–420 and 2026-12-27 lines 216–437). These documentation changes establish no rollout date or effective terminal state.

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

This 2026-11-07 Management API `latest` snapshot describes `GET /stores/{storeId}/terminalSettings` on the listed TEST `/v3` server. It reads settings configured for the identified store; those settings apply to terminals under the store unless an individual terminal has different values. The read does not establish on-device application or payment execution. See [[adyen]] and [[adyen-terminal-management]].

### Key takeaways · 2026-11-07

- `storeId` is the required path parameter and the unique store identifier. No query parameter or request body is listed. The caller's API credential needs Terminal settings read or read and write; reading sensitive settings additionally needs Terminal settings Advanced read and write. Live requests are rate limited, without a numerical limit in this reference.
- The documented success is `200`, with optional response groups including receipts, connectivity, gratuities, hardware, Terminal API URLs and shared key, payment/refund settings, standalone and offline features, surcharge, and Wi-Fi. Required markers within nested arrays do not make their optional parent groups mandatory. The `200` JSON is illustrative, including its passcode values; it does not state defaults or guarantee each group appears.
- Field descriptions retain consequential conditions: DCC enablement carries receipt/terms responsibilities; first contactless-currency change needs Adyen contact and a compliance check; unreferenced refunds carry liability for fraud or duplicates; store-and-forward prose requires `maxAmount`, `maxPayments`, and `supportedCardTypes` to be configured or inherited. These are field descriptions, not required inputs for this GET or evidence of activated features.
- Documented failures are `400` request problem, `401` authentication required, `403` insufficient permission, `422` validation error, and `500` server processing error. A `200` configuration read is not proof of a terminal's effective state, Live eligibility, compliance, authorization, capture, or settlement.

### Detail locators · 2026-11-07

- Purpose, role gates, Live rate-limit notice, TEST server, and store ID: pinned raw lines 5–29.
- `200` optional response schema, nested conditions, units, limits and defaults: pinned raw lines 31–196. Inspect lines 42, 47–56, 70–77, 103–105, 134–163, and 172–196 for feature-specific constraints.
- Error shapes: pinned raw lines 199–296. Illustrative `200` JSON: lines 298–419; the example includes passcodes at lines 395–399.

### Related · 2026-11-07

- [[adyen-terminal-management]] — terminal fleet configuration concept and task references.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/get/stores/(storeId)/terminalSettings/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/get/stores/(storeId)/terminalSettings/2026-11-07|2026-11-07 pinned GET store terminal settings reference]]
