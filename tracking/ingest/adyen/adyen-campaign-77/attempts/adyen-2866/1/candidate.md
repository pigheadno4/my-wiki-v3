---
title: "Adyen Management API: Update store terminal settings"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/patch/stores/(storeId)/terminalSettings"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/patch/stores/(storeId)/terminalSettings/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/patch/stores/(storeId)/terminalSettings/2026-11-07.md"
tags: [adyen, management-api, terminal-management, terminal-settings]
---

## Overview

The December 27, 2026 Management API reference lists a TEST v3 server for PATCH /stores/{storeId}/terminalSettings. Store settings apply unless an individual terminal has different values. Include the full containing object to change a parameter. To restore inheritance, empty or omit the parameter within that object. Omitted objects remain unchanged (lines 5–33).

## Key takeaways

Your API credential needs Management API—Terminal settings read and write, plus Management API—Terminal settings Advanced read and write for sensitive settings. Live rate limits apply (lines 15–26).

The request and 200 tables mark top-level settings optional. Store-and-forward requires maxAmount, maxPayments and supportedCardTypes through configuration or inheritance. Surcharge configurations require brand and currencies. Wi-Fi profiles require authType, bssType, ssid and wsec. Android also requires hiddenSsid despite its optional marker (lines 162–213, 437–488).

Only cellular-capable models at terminal level allow simcardStatus updates or retrieval (lines 43, 318). You are fully liable for losses from fraudulent or duplicate unreferenced refunds. Skip the Adyen payment app’s tip confirmation only if your own tipping app is installed on the same terminal. Set skipTipConfirmationOnTerminal to false if your app is absent (lines 147, 154, 422, 429).

A 200 confirms request success without establishing on-device application (lines 306–314).

> [!warning] Contradiction
> Conflict identified by the wiki in both captures remains unresolved. The Wi-Fi tables describe eapIntermediateCert for TLS, yet the PEAP request and 200 examples include it (2026-11-07 lines 186, 211–220, 444, 635–644 and 2026-12-27 lines 203, 228–237, 478, 669–678). The examples do not establish acceptance for PEAP.
>
> The November 7 wiki’s description of optional 200 fields needs qualification. Both captures mark top-level settings optional but require brand and currencies in each surcharge configuration and authType, bssType, ssid and wsec in each Wi-Fi profile. Android additionally requires the hiddenSsid field (2026-11-07 lines 414–450 and 2026-12-27 lines 448–484). The earlier wiki’s abbreviated refund warning also omitted who bears full liability. Both captures tell you that you are fully liable for losses resulting from fraudulent or duplicate unreferenced refunds (2026-11-07 lines 134, 392 and 2026-12-27 lines 147, 422).
>
> December expands both settings tables with second-SIM APN, accessibility, maintenance interval, sound volume, screen locking, preferred alternative payment method, receipt header formatting, tip confirmation and standalone reference and payment-button settings (2026-11-07 lines 41–56, 95–112, 135–145, 299–314, 353–370, 393–403 and 2026-12-27 lines 41–65, 104–125, 148–162, 316–340, 379–400, 423–437). The operation, credential roles, TEST server, inheritance rules and Live rate-limit notice remain unchanged (both dates lines 5–33). The additions document settings without establishing deployment dates or device application.

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

This 2026-11-07-captured Management API `latest` reference lists a TEST `/v3` server for `PATCH /stores/{storeId}/terminalSettings`. It updates settings for the store identified by required path `storeId`; individual-terminal values can override store values. [[adyen]] [[adyen-terminal-management]]

### Key takeaways · 2026-11-07

- Changing or resetting a parameter requires the **full containing object**. To restore a value inherited from a higher level, supply an empty value or omit that parameter within its containing object. Objects absent from the request are not updated.
- The caller's API credential requires **Management API—Terminal settings read and write**; sensitive settings additionally require **Management API—Terminal settings Advanced read and write**. Live requests have rate limits.
- Request-body setting groups are listed as optional in the table, with required nested fields where applicable. The shared `connectivity.simcardStatus` field is an endpoint-scope exception: it can be updated or received only at individual-terminal level, and only on models supporting cellular connectivity (raw lines 42 and 300). For store-and-forward, `maxAmount`, `maxPayments`, and `supportedCardTypes` must be configured in this request or inherited. In Wi-Fi profiles, `hiddenSsid` is table-optional but the prose says it is mandatory for Android terminals. The raw table also gives Wi-Fi profile field conditions and supported values.
- Enabling DCC carries receipt and terms-of-use responsibilities; unreferenced refunds carry fraud or duplicate-loss liability. Contact Adyen before the first `payment.contactlessCurrency` update so compliance requirements can be checked. Consult the raw fields for model, currency, image, amount, and default-hour limits.
- `200` reports request success and a settings representation with optional fields. It does not prove that a device has applied the configuration, that a payment occurred, or that Live eligibility or compliance has been established. The reference also lists `400`, `401`, `403`, `422`, and `500` errors.

> [!warning] Contradiction
> The Wi-Fi table describes `eapIntermediateCert` as for `eap: tls` (raw lines 186, 444), while the PEAP request and `200` response examples include that field (lines 217–220, 641–644). The examples do not settle the accepted condition.

### Detail locators · 2026-11-07

- Store scope, update/reset semantics, roles, Live notice and TEST server: raw lines 5–33.
- Request setting groups and constraints: raw lines 36–196; Wi-Fi request examples: lines 198–288.
- `200` response schema: raw lines 289–454; errors: lines 457–554; response examples: lines 556–787.

### Related · 2026-11-07

- [[adyen-terminal-management]]
- [[adyen]]

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/patch/stores/(storeId)/terminalSettings/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/patch/stores/(storeId)/terminalSettings/2026-11-07|PATCH store terminal settings, captured 2026-11-07]]
