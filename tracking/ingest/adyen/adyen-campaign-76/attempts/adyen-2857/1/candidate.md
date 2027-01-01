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

The 2026-12-27 Management API latest reference shows PATCH /merchants/{merchantId}/terminalSettings on the v3 TEST server. The caller updates settings for the required merchant account ID. Store or individual terminal overrides take precedence. Send the full containing object to change a parameter. To restore inheritance, send that object with the parameter empty or omitted. Omitted objects remain unchanged (lines 5–14, 26–34).

## Key takeaways

The API credential needs Management API—Terminal settings read and write, plus Management API—Terminal settings Advanced read and write for sensitive settings. Live rate limits are referenced without figures (lines 16–24).

The request and 200 tables mark top-level properties optional. Each surcharge configuration requires brand and currencies. Each Wi-Fi profile requires authType, bssType, ssid and wsec. Despite its optional marker, hiddenSsid is mandatory on Android. Store-and-forward requires maxAmount, maxPayments and supportedCardTypes in the request or inherited (lines 163–214, 438–489).

Set skipTipConfirmationOnTerminal to true only with your own tipping app installed on that terminal. Otherwise set it to false (line 155). Contact Adyen before first changing contactlessCurrency. Merchants bear full liability for fraudulent or duplicate unreferenced refund losses. Adyen recommends a limit and delay (lines 116, 148).

HTTP 200 describes successful processing with settings, and 204 has no additional content. Neither proves device application or payment execution (lines 307–315, 492–493).

> [!warning] Contradiction
> Conflict identified by the wiki persists in both captures. The 2026-11-07 and 2026-12-27 schemas describe wifiProfiles.profiles[].eapIntermediateCert for TLS, while both PEAP request and 200 examples include it (November lines 187, 212–220, 445, 620–629 and December lines 204, 229–237, 479, 654–663). Neither establishes PEAP acceptance or requiredness. The earlier wiki description that the schema limits the field to TLS overstated the wording, which does not explicitly prohibit PEAP.
>
> The 2026-11-07 wiki also overstated optionality in the 200 response. Both dates mark top-level properties optional but require brand and currencies within surcharge configurations and authType, bssType, ssid and wsec within Wi-Fi profiles. The Android hiddenSsid condition remains despite the No marker (November lines 415–424, 431–455 and December lines 449–458, 465–489).
>
> The operation, v3 TEST server, roles, inheritance and live rate-limit notice are unchanged (both dates lines 5–34). December expands both request and 200 schemas with second-SIM APN, accessibility, maintenance interval and volume settings (November lines 42–57, 300–315 and December lines 42–66, 317–341). It adds screenLockEnabled and changes screenLockPin wording from timeout to inactivity, adds a preferred alternative payment method and receipt header formats, and adds conditional tip-confirmation skipping and standalone reference and button controls (November lines 96–113, 137–146, 354–371, 395–404 and December lines 105–126, 150–163, 380–401, 425–438). The Wi-Fi examples and response codes remain unchanged (November lines 199–293, 458–753 and December lines 216–310, 492–787). These are documentation changes with no established rollout date or proof of device behavior.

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
