---
title: "Update one payment terminal's settings (Adyen Management API)"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/patch/terminals/(terminalId)/terminalSettings"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/patch/terminals/(terminalId)/terminalSettings/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/patch/terminals/(terminalId)/terminalSettings/2026-11-07.md"
tags: [adyen, management-api, point-of-sale, terminal-settings]
---

## Overview

The 2026-12-27 Management API reference documents PATCH /terminals/{terminalId}/terminalSettings for one payment terminal. It lists the Test v3 server and live rate limits. Your API credential needs Management API—Terminal settings read and write, plus Management API—Terminal settings Advanced read and write for sensitive settings (lines 5–33).

## Key takeaways

Include the full containing object to change a parameter. To restore inheritance, include that object and omit the parameter or supply an empty value. Omitted objects remain unchanged (lines 9–13).

Only cellular-capable models support receiving or updating connectivity.simcardStatus, and only at terminal level. ACTIVATED may still require enabling cellular connectivity in Network settings (lines 41–43).

Enabling DCC makes you responsible for DCC receipt requirements and terms of use. Contact Adyen before your first payment.contactlessCurrency update for a compliance check. Set the currency for moto.maxAmount through standalone.currencyCode. Do not enable standalone unless you use a standalone solution (lines 47–48, 77–79, 114–115).

You are fully liable for losses from fraudulent or duplicate unreferenced refunds. Adyen recommends an unreferenced refund limit and refund delay. Set skipTipConfirmationOnTerminal to true only if your own tipping app is installed on the same terminal. If absent, set it to false (lines 147–154).

The request and 200 schemas have optional top-level settings, nested surcharge and Wi-Fi requirements, an Android hiddenSsid exception and store-and-forward configuration or inheritance requirements (lines 162–213, 437–488). A 200 confirms request success without proving device application or payment execution (lines 306–314).

> [!warning] Contradiction
> Conflict in both captures. The wiki identifies a discrepancy between the TLS description of eapIntermediateCert and its inclusion in PEAP request and 200 examples. Neither capture settles PEAP validation (2026-11-07 lines 186, 211–217, 444, 638–644 and 2026-12-27 lines 203, 228–234, 478, 672–678).
>
> The 2026-11-07 wiki overstated the effect of ACTIVATED by saying activation alone does not enable cellular networking. Both captures say the SIM is activated and cellular connectivity may still need to be enabled in the terminal’s Network settings. Neither establishes that another action is always necessary. Receiving or updating connectivity.simcardStatus remains restricted to terminal level on cellular-capable models. December separately adds connectivity.sim2Apn for a third-party SIM in the second slot (2026-11-07 lines 41–42, 299–300 and 2026-12-27 lines 41–43, 316–318).
>
> The 2026-11-07 wiki also described 200 field optionality too broadly. Both captures mark top-level settings optional but require brand and currencies within surcharge configurations and authType, bssType, ssid and wsec within Wi-Fi profiles. Android additionally requires specifying hiddenSsid despite its optional marker (2026-11-07 lines 414–450 and 2026-12-27 lines 448–484). The earlier refund summary obscured who bears the losses. Both captures warn that you are fully liable for losses resulting from fraudulent or duplicate unreferenced refunds (2026-11-07 lines 134, 392 and 2026-12-27 lines 147, 422).
>
> The operation, roles, Test v3 server, live rate-limit notice and update rules remain unchanged (both dates lines 5–33). Both retain the DCC compliance responsibility, the first contactless-currency update check and the MOTO currency requirement with its standalone restriction (2026-11-07 lines 46–47, 68–70, 104–105 and 2026-12-27 lines 47–48, 77–79, 114–115).
>
> December adds optional accessibility, maintenance and volume controls to both settings schemas (2026-11-07 lines 53–56, 311–314 and 2026-12-27 lines 54–65, 329–340). November described unlocking after a timeout. December specifies inactivity, adds screenLockEnabled and explains when a PIN is required. It also adds a preferred alternative payment method and receipt header formats (2026-11-07 lines 95–112, 353–370 and 2026-12-27 lines 104–125, 379–400). December adds the conditional Adyen app tip-confirmation skip and standalone reference and display controls (2026-11-07 lines 135–145, 393–403 and 2026-12-27 lines 148–162, 423–437).
>
> The Wi-Fi examples, success meaning and error schemas remain unchanged (2026-11-07 lines 198–294, 457–814 and 2026-12-27 lines 215–311, 491–848). The documentation changes establish no rollout date or successful device application.

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

This 2026-11-07 capture of Adyen Management API `latest` documents `PATCH /terminals/{terminalId}/terminalSettings` for settings on the uniquely identified payment terminal. The listed server is Test `/v3`; Live requests have rate limits. The API credential needs `Management API—Terminal settings read and write`, plus `Management API—Terminal settings Advanced read and write` for sensitive settings.

### Key takeaways · 2026-11-07

- `terminalId` is the required path parameter. The request-body table marks its top-level settings objects optional, but included objects follow explicit replacement/reset rules: include the full containing object to change a parameter; to restore inheritance from a higher level, include that full object and give the parameter an empty value or omit it. Objects absent from the request are not updated. The raw does not specify a request-wide idempotency key.
- The body spans receipts, connectivity, DCC, gratuities, hardware, kiosk mode, localization, MOTO, Terminal API (`nexo`), offline processing, passcodes, payment, refunds, standalone, store-and-forward, surcharge, Wi-Fi profiles and other terminal settings. Consult the raw for field types, nested requirements, values, limits and model constraints. In particular, `wifiProfiles.profiles` has required nested fields, and `hiddenSsid` is table-optional but described as mandatory for Android terminals. Store-and-forward `maxAmount`, `maxPayments` and `supportedCardTypes` must be configured in the request or inherited from a higher level.
- Material qualifications: enabling DCC carries receipt/terms compliance responsibility; Adyen says to contact it before the first contactless-currency update for a compliance check; unreferenced refunds create full liability for fraudulent or duplicate losses, with limit/delay recommended. `moto.maxAmount` needs `standalone.currencyCode`, but the text cautions against enabling standalone outside a standalone solution. Cellular `simcardStatus` is terminal-level and model-limited, and `ACTIVATED` does not by itself enable cellular networking on the device.
- A `200` response has a terminal-settings schema with optional fields. It records API success, not proof that the device has applied every setting, passed a compliance check, become payment-ready, or processed a payment. The reference lists `400`, `401`, `403`, `422` and `500` errors.

> [!warning] Contradiction
> The Wi-Fi field description says `eapIntermediateCert` is for EAP TLS, but the PEAP request and `200` response examples include it in a PEAP profile. The capture does not establish whether PEAP accepts that field; treat the examples as illustrative rather than a validation rule.

### Detail locators · 2026-11-07

- Raw lines 5–36: update/reset rules, credential roles, Live rate limits, Test server and terminal ID.
- Raw lines 36–196: request schema, nested required fields, defaults, units, limits and consequential conditions.
- Raw lines 198–288: PEAP/PSK and TLS request examples; compare `eapIntermediateCert` at lines 186 and 217.
- Raw lines 289–454: `200` response schema; lines 457–554: error responses.
- Raw lines 556–813: two illustrative `200` settings responses, including the PEAP field at line 644.

### Related · 2026-11-07

- [[adyen]]
- [[adyen-terminal-management]]

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/patch/terminals/(terminalId)/terminalSettings/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/patch/terminals/(terminalId)/terminalSettings/2026-11-07|PATCH terminal-specific settings, 2026-11-07 capture]]
