---
title: "Schedule terminal actions to deploy Android apps and certificates"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/android-terminals/deploy-apps/terminal-actions-api"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/point-of-sale/android-terminals/deploy-apps/terminal-actions-api/2026-12-27.md"
  - "adyen/docs/point-of-sale/android-terminals/deploy-apps/terminal-actions-api/2026-09-15.md"
tags: [adyen, point-of-sale, android-terminals, management-api, app-deployment, terminal-actions]
---

## Overview

Adyen’s Management API lets you schedule installation of a new app or version, removal of an old app or version, installation of a new certificate and removal of an expired certificate on Android payment terminals in Terminal API or standalone integrations. Replace required certificates before expiry. The guide establishes no expiry validation rule (2026-12-27, lines 19–36, 51–60, 849–855, 1350–1352, 1931–1934).

## Key takeaways

Your API credential needs an API key and the Management API roles Terminal actions read, Terminal actions read and write, and Terminal settings read. Live scheduling requests are rate-limited (lines 31–36).

Check app requirements, upload the app and any required certificate in the Customer Area, then obtain ready file IDs and target terminal IDs (lines 64–78, 440–450, 831–841, 870–876, 1331).

POST /terminals/scheduleActions requires terminalIds and actionDetails with type and the corresponding appId or certificateId. Submit one action for up to 100 terminals. A supplied storeId must match every target. Any terminal ID validation error blocks the entire batch (lines 1337–1352, 2470–2478).

Undated actions run immediately upon configuration receipt. Dated actions run at the first subsequent maintenance call in the terminal’s time zone, or at the specified time with an active WebSocket connection. An affected open app closes. Adyen recommends keeping terminals powered and connected overnight (lines 40–47, 1349).

After validation, totalScheduled and totalErrors count planning outcomes. Use each scheduled terminal’s TRAC action ID from items with GET /companies/{companyId}/terminalActions/{actionId}. The curl example omits the company ID. You can check only actions you planned. Of pending, successful, failed and cancelled, only successful confirms successful execution (lines 2509–2513, 2552–2577).

> [!warning] Contradiction
> Conflict in the wiki’s 2026-10-14 timing summary needs qualification. The 2026-09-15 timing section described undated Android actions at the next maintenance call or immediately with WebSockets enabled, and dated actions at the first subsequent terminal-local maintenance call or exactly on time with WebSockets enabled. The wiki presented these exceptions without acknowledging that September’s scheduledAt row gave only maintenance-call timing, including for an empty value (2026-09-15, lines 38–44, 763).
>
> The 2026-12-27 guide ties undated execution to receipt of the configuration change. For dated actions, the first maintenance call after the specified terminal-local time remains the general rule. The timing section specifies an active WebSocket connection for exact execution, while the app-specific scheduledAt row says WebSockets enabled. Enablement alone does not establish an active connection. December omits September’s default restart hour and explicit Android exemption here. This establishes no new reboot requirement (2026-09-15, lines 38–44, 763, and 2026-12-27, lines 40–47, 1349).
>
> The 2026-10-14 wiki also described certificate removal too broadly. Both guides specify installing a new certificate, replacing a required certificate before expiry and uninstalling an expired certificate. Both illustrate a 2021 uninstall request using a certificate ID whose listed expiry is in 2038. Neither example establishes successful removal or an expiry validation rule (2026-09-15, lines 52–59, 464–470, 764–766, 1046–1049, and 2026-12-27, lines 53–60, 849–855, 1350–1352, 1931–1934).
>
> The one-action limit, 100-terminal maximum, batch validation, possible per-terminal planning failures and separate caller-planned action status check remain unchanged. Both action-details curl examples omit the company ID shown in the endpoint path (2026-09-15, lines 751–766, 1290–1298, 1329–1333, 1372–1397, and 2026-12-27, lines 1337–1352, 2470–2478, 2509–2513, 2552–2577).
>
> December separates newer and earlier library examples. For app installation, September showed Java v25.0.0. December shows Java v38.0.0 to latest and v25.0.0 to v37.0.0 (2026-09-15, lines 794–820, and 2026-12-27, lines 1356–1358, 1382–1415, 1653, 1677–1703). These examples establish no mandatory upgrade or live rollout date.

## Related

- [[adyen]] · [[adyen-android-terminals]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's dated Management API guide explains how to schedule installation or removal of an Android app, app version, or certificate on Adyen Android payment terminals. This is terminal fleet administration for a Terminal API integration or standalone solution, separate from Terminal API payment messaging and merchant-phone Mobile SDK use. The guide's test-endpoint and language-library snippets illustrate requests; they do not establish a live deployment outcome or current model/firmware eligibility. [[adyen]] [[adyen-android-terminals]]

### Key takeaways · 2026-09-15

- An API credential needs an API key and Management API roles for Terminal actions read, Terminal actions read and write, and Terminal settings read. The hardware scope is Android payment terminals. Live scheduling endpoints have rate limits. See `## Requirements` in the pinned raw.
- The guide first routes app requirements and Customer Area upload; Adyen signs and converts uploaded apps, and signs uploaded certificates where needed. The company-level GET endpoints list uploaded apps or certificates in `ready` status and provide their IDs; `ready` is an upload state, not proof of installation. See `## Android terminal actions` and `## 1. Get Android app and certificate IDs`.
- Android actions bypass the ordinary restart-hour wait (06:00 AM by default for other configuration changes). Without `scheduledAt`, an action takes effect at the next maintenance call, or immediately if WebSockets are enabled. With a date/time, it takes effect at the first maintenance call after that time in the terminal's time zone, or at the specified time if WebSockets are enabled. Keep terminals on and network-connected overnight as Adyen recommends for maintenance. An affected app that is open closes when the action runs. See `## When planned actions take effect`.
- A scheduling request specifies one action for up to 100 terminal IDs. If any terminal ID fails validation, none are scheduled; after IDs pass validation, the response can still report per-terminal scheduling failures. An optional `storeId` must match the terminals' assigned store. `totalScheduled` counts planned actions, not completed actions. See `## 3. Schedule an Android terminal action`.
- A returned `TRAC` action ID can be queried for `pending`, `successful`, `failed`, or `cancelled` status and a result when present. Details are available for actions you planned, not Adyen-planned actions. See `## Get terminal action details`.

> [!warning] Contradiction
> This Android scheduling guide marks `actionDetails` and `terminalIds` required for its flow. The separately captured Management API v3 [[source-adyen-api-explorer-management-latest-post-terminals-scheduleactions]] marks both request properties `No` in its Required column. Its maintenance-call wording also omits this guide's WebSockets timing exception. Preserve these source scopes; the API table does not establish that the Android flow can omit those fields or that every action waits for maintenance.

### Detail locators · 2026-09-15

- `## 1. Get Android app and certificate IDs`: GET `/companies` for company identity, then company-level `/androidApps` or `/androidCertificates` for ready IDs; response fields, pagination and dated library examples.
- `## 2. Get terminal IDs`: GET `/terminals`, filters by merchant, store, country and brand model, paginated response, and terminal ID extraction. Its S1E/S1F2 and firmware values are examples, not a universal compatibility list.
- `## 3. Schedule an Android terminal action`: POST `/terminals/scheduleActions`, `terminalIds`, optional `storeId` and `scheduledAt`, app/certificate `actionDetails`, 422 `invalidFields` reasons, and `totalScheduled`/`totalErrors`/`items` response interpretation.
- `## Get terminal action details`: GET `/companies/{companyId}/terminalActions/{actionId}`, action status and result fields. The raw curl example omits the company ID in its displayed URL; use the linked endpoint shape rather than copying that example as an authoritative path.

### Related · 2026-09-15

- [[adyen-android-terminals]] — central route for apps deployed to Adyen Android payment terminals.
- [[adyen-terminal-api]] — distinguishes payment messaging from Management API terminal administration.
- [[adyen-pos-store-management]] — related Management API store administration, including assignment and store identity; it does not define this Android app deployment action.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/android-terminals/deploy-apps/terminal-actions-api/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/android-terminals/deploy-apps/terminal-actions-api/2026-09-15|Adyen schedule terminal actions to deploy apps, fetched 2026-09-15]]
