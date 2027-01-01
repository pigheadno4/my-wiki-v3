---
title: "Adyen Management API: Update merchant terminal settings"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/patch/merchants/(merchantId)/terminalSettings"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/terminalSettings/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/terminalSettings/2026-11-07.md"
tags: [adyen, management-api, point-of-sale, terminal-settings]
---

## Overview

The 2026-12-27 Management API latest reference documents PATCH /merchants/{merchantId}/terminalSettings on the v3 TEST server. The caller supplies the required merchantId. Merchant settings apply unless a store or terminal overrides them. Send the full containing object to change a parameter. Empty or omit that parameter within the full object to restore inheritance. Omitted objects remain unchanged (lines 5–14, 26–34).

## Key takeaways

The API credential needs Management API—Terminal settings read and write, plus Management API—Terminal settings Advanced read and write for sensitive settings. Live rate limits are unspecified here (lines 16–24).

The request and 200 tables mark top-level properties optional. Surcharge configurations require brand and currencies. Wi-Fi profiles require authType, bssType, ssid and wsec, plus hiddenSsid on Android despite its optional marker. Store-and-forward requires maxAmount, maxPayments and supportedCardTypes supplied or inherited (lines 163–214, 438–489).

connectivity.sim2Apn configures a third-party SIM in slot two. Only cellular-capable models permit updating or receiving simcardStatus, exclusively at terminal level. Enabling DCC entails receipt and terms obligations. Specify the MOTO maximum’s currency through standalone.currencyCode. Enable standalone only for a standalone solution (lines 42–49, 78–80).

The accessibility button requires supportAccessibility true. Maintenance calls have a 15–720 minute interval, default 180. Volume ranges from 25–100%, defaulting to 70% for contactless and 80% for error and normal sounds. Android uses normal for all three without separate error or contactless controls. Unlocking after inactivity requires both screenLockEnabled true and a configured screenLockPin (lines 55–66, 105–110).

Contact Adyen before first changing contactlessCurrency. Merchants bear full liability for fraudulent or duplicate unreferenced refund losses. Adyen recommends a limit and delay. Set skipTipConfirmationOnTerminal true only with your own tipping app installed on that terminal, otherwise false (lines 116, 148, 155).

HTTP 200 indicates request success with a settings representation. HTTP 204 indicates successful processing without additional content. Neither proves device application or payment execution (lines 307–315, 492–493).

> [!warning] Contradiction
> Conflict identified by the wiki persists across 2026-11-07 and 2026-12-27. The earlier wiki concept overstated the TLS description of wifiProfiles.profiles[].eapIntermediateCert as an exclusive restriction. Both schemas describe the field for TLS without expressly prohibiting PEAP, while both PEAP request and 200 examples include it. Neither capture resolves PEAP acceptance or requiredness (2026-11-07 lines 187, 212–220, 445, 620–629 and 2026-12-27 lines 204, 229–237, 479, 654–663).
>
> The 2026-11-07 wiki also overstated the optionality of 200 response fields. Both dates mark top-level properties optional but require brand and currencies within surcharge configurations and authType, bssType, ssid and wsec within Wi-Fi profiles. The Android hiddenSsid requirement remains despite the No marker (2026-11-07 lines 415–455 and 2026-12-27 lines 449–489).
>
> The merchant PATCH, v3 TEST server, credential roles, inheritance rules and live rate-limit notice remain unchanged (both dates lines 5–34). December adds optional second-slot SIM APN, accessibility, maintenance interval and volume settings to both request and 200 schemas. The terminal-level restriction on SIM status remains (2026-11-07 lines 42–57, 300–315 and 2026-12-27 lines 42–66, 317–341).
>
> November described screenLockPin after a timeout. December describes inactivity and adds screenLockEnabled, which requires a configured PIN to enforce entry. December also adds a preferred alternative payment method button and receipt header styles, conditional skipping of Adyen app tip confirmation, and standalone merchant reference and button controls (2026-11-07 lines 96–113, 137–146, 354–371, 395–404 and 2026-12-27 lines 105–126, 150–163, 380–401, 425–438).
>
> The Wi-Fi examples, success descriptions and error contracts remain unchanged (2026-11-07 lines 199–293, 458–753 and 2026-12-27 lines 216–310, 492–787). The expanded schemas establish documented configuration options without establishing rollout timing, live eligibility or actual device behavior.

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

This 2026-11-07 capture of the Management API `latest` reference documents `PATCH /merchants/{merchantId}/terminalSettings` on the shown TEST v3 server (`https://management-test.adyen.com/v3`). It updates settings for the merchant account identified by required path `merchantId`. Settings apply to its terminals unless a store or terminal has a lower-level override. This is a configuration endpoint, not a [[adyen-terminal-api]] payment request. [[adyen]] · [[adyen-terminal-management]]

### Key takeaways · 2026-11-07

- To change a parameter, send its **full containing object**, including other parameters to retain. To restore an inherited higher-level value, send that full object with the parameter empty or omitted. Omitted objects are not updated. This is not a field-by-field patch.
- The API credential needs **Management API—Terminal settings read and write**; sensitive settings additionally need **Management API—Terminal settings Advanced read and write**. Live requests are subject to rate limits, without a numeric limit specified here.
- The request table marks top-level settings objects optional. Nested requirements apply when their containing structures are used: `surcharge.configurations[]` marks `brand` and `currencies` required; `wifiProfiles.profiles[]` marks `authType`, `bssType`, `ssid`, and `wsec` required. Its `hiddenSsid` table flag is No, but the prose makes it mandatory for Android terminals because they rely on that setting to connect to any network (raw line 189). The `storeAndForward` prose requires `maxAmount`, `maxPayments`, and `supportedCardTypes` to be configured in the request or inherited from a higher level. `kioskAppOnStartup` must be in `allowedAppsInKioskMode`.
- Material feature cautions: enabling DCC carries receipt-requirement and terms responsibilities; contact Adyen before the first `payment.contactlessCurrency` update for a compliance check; enabling unreferenced refunds carries liability for fraudulent or duplicate refunds, with a recommended limit and delay. `connectivity.simcardStatus` can be updated or received only at terminal level on cellular-capable models, despite its appearance in this shared schema. The MOTO maximum-amount description points to `standalone.currencyCode` and cautions against enabling standalone outside a standalone solution.
- `200` says the request succeeded and describes a settings representation whose fields are optional; `204` has no additional content. Neither response establishes that a terminal has applied settings, accepted a payment, or settled funds. The captured reference lists `400`, `401`, `403`, `422`, and `500` errors. It states no idempotency, deletion, reversal, review, or activation contract for this PATCH.

> [!warning] Contradiction
> The `wifiProfiles.profiles[].eapIntermediateCert` schema describes the field for `eap` `tls` (raw lines 187 and 445), but the illustrative PEAP request and `200` response include it (lines 212–220 and 620–629). The captured reference does not resolve whether this field is accepted or required for PEAP. Do not infer PEAP acceptance or a PEAP requirement from those examples.

### Detail locators · 2026-11-07

- Endpoint, inheritance, full-object/reset semantics, roles, live limit and server: raw lines 5–27.
- Path and request schema: raw lines 29–197. Defaults, units and bounds include `hardware.resetTotalsHour`/`restartHour` default 06:00 terminal time with 0–23 bounds (lines 54–57), gratuity options capped at four or three plus custom (49–53), and store-and-forward amounts in minor units (146–156). Wi-Fi profile types and conditional EAP fields are at 173–197.
- Illustrative PEAP/PSK and TLS request examples: raw lines 199–289. Response schemas, status and errors: lines 290–559. Illustrative `200` response examples: lines 561–752. Example values do not establish guaranteed returned fields or applied device state.

### Related · 2026-11-07

- [[adyen]] · [[adyen-terminal-management]] · [[adyen-terminal-api]]

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/terminalSettings/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/terminalSettings/2026-11-07|2026-11-07 captured merchant terminal-settings PATCH reference]]
