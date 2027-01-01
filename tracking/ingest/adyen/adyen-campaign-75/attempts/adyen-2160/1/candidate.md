---
title: "Adyen Docs: Configure terminal features with Management API"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/automating-terminal-management/configure-terminals-api"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/automating-terminal-management/configure-terminals-api/2026-12-27.md"
  - "adyen/docs/point-of-sale/automating-terminal-management/configure-terminals-api/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-management, management-api, terminal-settings]
---

## Overview

The 2026-12-27 Adyen guide covers Management API configuration of POS terminal settings and standby logos. Lower levels override inherited values from company through merchant and store to terminal. Operators cannot configure Adyen’s PSP level (lines 36–43, 81–94).

## Key takeaways

A POS integration needs an API credential, key and Terminal settings read and read and write roles. Sensitive settings require Terminal Advanced settings read and write as well. Cloud Terminal API integrations may reuse their key. Live terminal settings requests are rate limited (lines 29–34, 65–79).

Check the target’s current configuration and the inherited fallback before removal. PATCH /terminalSettings requires full changed objects. Omitted objects stay unchanged, but omitting or emptying a parameter inside a supplied object restores inheritance (lines 802–809, 1248–1256, 2204–2221).

GET or PATCH /terminalLogos handles one logo per request. Supply the model above terminal level. PATCH data contains a model-compatible Base64 image or an empty string for removal (lines 447–454, 1267–1320, 1756–1758).

Terminals need internet access. With an active WebSocket, most changes apply immediately and some await maintenance. Otherwise terminals download at maintenance and apply on reboot. Operators can trigger a manual download and restart. New terminals can be configured once shipped and apply settings at boarding (lines 2802–2817).

> [!warning] Contradiction
> Conflict with the earlier wiki’s general timing rule. The 2026-10-14 wiki summary at line 23 presented maintenance download and restart as the path for existing terminals. The 2026-09-15 guide described that automatic sequence but also gave a manual download and restart for an immediate passcode switch (lines 1483–1491). The 2026-12-27 guide limits that automatic sequence to terminals without an active WebSocket and requires internet access. With an active WebSocket, most changes arrive and apply immediately. Some arrive immediately but apply at a maintenance call. Calls occur every 180 minutes. The fallback reboot is at the configured restart hour, usually 6:00 AM. Operators can now find general manual update guidance in place of the passcode menu steps (lines 2802–2805). Both guides allow terminal-level configuration from shipment and describe activation at boarding (2026-09-15 lines 1493–1503, 2026-12-27 lines 2807–2817).
>
> The 2026-10-14 wiki’s logo summary at line 22 also needs a narrower reading. GIF conversion to a single frame applies when dimensions mismatch. The model table gives no numeric file-size limit for rows marked for dimension validation and only dashes for V200cPlus (2026-09-15 lines 722–754, 2026-12-27 lines 1275–1307). December changes the brightness table spelling from displayMaximumBacklight to displayMaximumBackLight, matching both GET examples (2026-09-15 lines 49, 665–667, 2026-12-27 lines 51, 1218–1220). This does not establish an API rename.
>
> December separates newer and earlier SDK examples. The 2026-09-15 Node JavaScript v16.2.0 store PATCH includes signatureSettings and gratuities (lines 1330–1357). The 2026-12-27 earlier JavaScript example retains both, while the v30.0.0 to latest example supplies only gratuities despite the two-action introduction (lines 2225–2228, 2377–2402, 2647–2674). Both guides leave omitted objects unchanged (2026-09-15 lines 699–703, 2026-12-27 lines 1252–1256). The wiki therefore cannot infer a signature change from the newer JavaScript request.

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2026-09-15 POS guide describes configuring terminal features through the Management API instead of Customer Area. It covers terminal settings and logos at company, merchant, store, and terminal levels. This is fleet configuration, not a Terminal API payment request or evidence that settings are currently available for a merchant. [[adyen]] · [[adyen-terminal-management]] · [[adyen-terminal-api]]

### Key takeaways · 2026-09-15

- The guide requires a POS integration and an API credential with an API key and Management API Terminal settings read/read-and-write roles. Sensitive settings that can affect Terminal API communications require the additional Terminal Advanced settings read-and-write role. A cloud-communications Terminal API integration may reuse its API key. Live terminal-settings Management API endpoints are rate limited; consult the linked rate-limit page for current limits.
- Settings inherit downward from company to merchant to store to terminal. A setting at a lower level replaces an inherited higher-level value; Adyen's PSP level sits above company and cannot be configured by this API. Choose the level by the desired affected terminals and inspect its current configuration and inherited values before removing anything.
- GET and PATCH use `/terminalSettings` for settings and the separate `/terminalLogos` route for standby logos. Both route families have company, merchant, store, and terminal variants. Company, merchant, and store logo requests specify the terminal model; terminal-level logo requests infer it from terminal ID. Only one logo is retrieved or updated per request.
- For `/terminalSettings` PATCH, provide the full object for each setting group being changed. Omitted objects remain unchanged, but an omitted parameter inside a supplied object is removed at that level; an empty value is also documented for restoring an inherited value. Read the existing object and higher-level fallback first. The guide does not establish a general `null` removal rule.
- For `/terminalLogos` PATCH, `data` is a Base64-encoded model-appropriate image; an empty string removes that level's logo and returns an inherited higher-level logo. The raw model table gives dimensions and size limits and says mismatched BMP/JPG/JPEG/PNG images are resized while GIFs become a single frame.
- Existing terminals download changes on an automatic maintenance call every 180 minutes; the changes take effect after a restart, normally at the configured restart hour (usually 6:00 AM). The guide gives a manual configuration update for an immediate passcode switch. Newly shipped terminals can be configured at terminal level and take those settings when boarded.

### Detail locators · 2026-09-15

- **Prerequisites and scope:** raw `Requirements` (lines 21–32) and `Configurable features` (lines 34–77). The table identifies available setting groups and exceptions: SIM status is terminal-only; Tap to Pay settings are unavailable at terminal level. Sensitive groups include `nexo`, passcodes, and Wi-Fi profiles. More settings require Customer Area. The raw's API Explorer links use `Management/latest` and examples use `management-test.adyen.com/v3`; neither proves a current live version or account entitlement.
- **Inheritance and reads:** `Inheritance of settings` (lines 79–92), then `Get current settings` (lines 94–694). Discover company, merchant, store, or terminal IDs through the respective list routes. Logo GET needs a model query above terminal level and returns Base64 `data`; settings GET returns current configuration.
- **Update semantics:** `Update settings` (lines 695–708) and `Update other settings` (lines 1181–1479). PATCH routes exist at each of the four levels. The raw's store example is illustrative and mixes `signatureSettings` with the table/GET example's `signature`; consult the current API schema before building a payload. Its empty gratuity fields are an example of removal, not proof that every field accepts an empty string or `null`.
- **Logo conditions:** `Update terminal logo` (lines 710–1179) has the per-model dimensions, file formats, size table, Base64 upload and empty-`data` removal examples. Consult that table before uploading.
- **Propagation:** `When new settings take effect` (lines 1481–1503) distinguishes API update, terminal download, restart, and boarding.

### Related · 2026-09-15

- [[adyen-terminal-management]] — terminal fleet configuration and Management API task guides
- [[adyen-pos-store-management]] — neighboring account/store creation and payment-method administration
- [[adyen-terminal-api]] — payment messaging and communications boundary
- [[adyen-api-access]] — API credential and role context

### Related raw API references · 2026-09-15

The linked Management API Explorer schemas, rate-limit page, Customer Area, network/Wi-Fi guidance, and boarding guidance were not read for this entry. Use them as navigation only.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/automating-terminal-management/configure-terminals-api/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/automating-terminal-management/configure-terminals-api/2026-09-15|Adyen Configure terminal features with Management API, fetched 2026-09-15]]
