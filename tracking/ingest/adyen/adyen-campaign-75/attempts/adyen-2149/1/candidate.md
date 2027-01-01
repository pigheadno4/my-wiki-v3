---
title: "Schedule terminal actions to deploy Android apps and certificates"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/android-terminals/deploy-apps/terminal-actions-api"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/android-terminals/deploy-apps/terminal-actions-api/2026-12-27.md"
  - "adyen/docs/point-of-sale/android-terminals/deploy-apps/terminal-actions-api/2026-09-15.md"
tags: [adyen, point-of-sale, android-terminals, management-api, app-deployment, terminal-actions]
---

## Overview

Adyen’s Management API lets you schedule app, app version and certificate installation or removal on Android payment terminals in a Terminal API integration or standalone solution. You can check the outcome of actions you planned. The guide requires an API key and the Management API roles Terminal actions read, Terminal actions read and write, and Terminal settings read. Live scheduling endpoints are rate-limited (2026-12-27, lines 19–36, 51–60, 2550–2556).

## Key takeaways

Check app requirements, upload the app and any required certificate in the Customer Area, then obtain ready file IDs and target terminal IDs. Replace required certificates before expiry (lines 53–78, 440–450, 831–841, 870–876, 1331).

POST /terminals/scheduleActions requires terminalIds and actionDetails with the action type and corresponding appId or certificateId. Submit one action for up to 100 terminals. A supplied storeId must match all targets. Any terminal ID validation error blocks the whole batch. After validation, planning can still fail per terminal (lines 1337–1352, 2470–2478, 2509–2513).

Without a date, the terminal acts immediately upon receiving the configuration change. For a specified time, it acts at the first subsequent maintenance call in its time zone, or at the exact time with an active WebSocket connection. An affected open app closes. Adyen recommends keeping terminals powered and connected overnight (lines 40–47, 1349).

> [!warning] Contradiction
> Conflict in the wiki’s earlier timing summary needs qualification. The 2026-10-14 wiki presented the WebSocket exceptions as an unqualified account of the 2026-09-15 guide. Its timing section did describe immediate undated execution and exact timed execution with WebSockets enabled, but its scheduledAt row described only maintenance calls, including for an empty value (2026-09-15, lines 38–44, 763). The 2026-12-27 guide ties undated execution to receipt of the configuration change and retains the first maintenance call after a specified terminal-local time. Its timing section specifies an active WebSocket connection for exact execution, while the app-specific scheduledAt row says enabled (lines 40–45, 1349). Enabling WebSockets alone does not establish an active connection. December no longer states the default restart hour or explicit Android exemption here. That omission establishes no new reboot requirement. The earlier wiki also described certificate removal generally. Both action lists specifically describe uninstalling an expired certificate and replacing a needed certificate before expiry, without establishing an expiry validation rule (2026-09-15, lines 52–59, 764–766, 1046–1049, and 2026-12-27, lines 53–60, 1350–1352, 1931–1934). The single-action limit, 100-terminal maximum, validation behavior and separate outcome check remain unchanged (2026-09-15, lines 751–766, 1329–1333, 1372–1397, and 2026-12-27, lines 1337–1352, 2509–2513, 2552–2577). December separates newer and earlier library examples, including Java v38.0.0 to latest and v25.0.0 to v37.0.0 for app installation, where September showed v25.0.0 (2026-09-15, lines 794–820, and 2026-12-27, lines 1356–1358, 1382–1415, 1653, 1677–1703). These examples establish no mandatory upgrade or live rollout date.

## Related

- [[adyen]] · [[adyen-android-terminals]]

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
