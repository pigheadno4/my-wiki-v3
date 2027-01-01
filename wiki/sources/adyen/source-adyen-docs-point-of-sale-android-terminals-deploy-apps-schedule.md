---
title: "Adyen Docs: Schedule Android app deployment in Customer Area"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/android-terminals/deploy-apps/schedule"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/android-terminals/deploy-apps/schedule/2026-12-27.md"
  - "adyen/docs/point-of-sale/android-terminals/deploy-apps/schedule/2026-09-15.md"
tags: [adyen, point-of-sale, android-terminals, app-deployment, customer-area]
---

## Overview

The 2026-12-27 guide explains how Customer Area users schedule installation or removal of apps and certificates on selected Adyen Android payment terminals in Terminal API or standalone integrations. Assets must already be uploaded. The Merchant POS Terminal Management Admin role is specified for Customer Area uploads (lines 17–30).

## Key takeaways

Under Devices > Terminal apps > Apps, verify Ready status, select the app, action and version, choose timing and terminals, then review and schedule the plan (lines 38–62).

The app introduction says terminals act immediately after receiving the configuration change. The Schedule now wording is unclear about the delay. For a specified date and time in the terminal’s time zone, the first subsequent maintenance call applies unless an active WebSocket connection enables execution at the specified time (lines 34, 51–54).

Under Certificates, select the action, certificate and terminals, then confirm Install or Uninstall. Terminals act immediately after receiving the configuration change. Both app and certificate actions require power and network connectivity to succeed (lines 34, 66–81).

Checking deployed apps through Settings > Apps requires a passcode. Opening the Apps menu immediately executes a pending app installation or removal (lines 83–91).

> [!warning] Contradiction
> Conflict. On 2026-09-15, the guide described automatic maintenance calls for both apps and certificates, the next call for Schedule now and the first call after a specified app deployment time (lines 34, 53–54, 66). The earlier wiki overview (line 14) overstated maintenance as the execution rule for all actions. Even on 2026-09-15, opening the terminal’s Apps menu immediately executed a scheduled app change (lines 83–91). On 2026-12-27, the app and certificate introductions instead describe immediate action upon receipt of a configuration change (lines 34, 66). The wiki reads the app introduction as broader than the timing instructions. Schedule now says “almost after” receipt, leaving the delay unclear. A dated app action still uses the first subsequent maintenance call, now explicitly in the terminal’s time zone, with exact scheduled execution when a WebSocket connection is active (lines 53–54). Both captures retain the upload prerequisites, app Ready check, power and network conditions and Apps-menu trigger (lines 19–30, 34–40, 66, 83–91 in each). Neither establishes completion when the user submits the plan.

## Related

- [[adyen]] · [[adyen-android-terminals]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2026-09-15 snapshot explains how a Customer Area user schedules installation or removal of uploaded Android apps and certificates on selected Adyen-provided Android payment terminals. The terminal performs the action during an automatic maintenance call, subject to power and network connection. This is on-terminal deployment administration, not a Terminal API payment operation or proof that an app or certificate is currently installed. [[adyen]] · [[adyen-android-terminals]]

### Key takeaways · 2026-09-15

- The page applies to Android terminals in a Terminal API integration or standalone solution. Apps and certificates must first be uploaded to Customer Area; its role table names **Merchant POS Terminal Management Admin** for Customer Area upload. For an app action, verify **Ready** status before selecting the app. The raw does not extend that explicit Ready check to the separate certificate flow.
- In **Devices > Terminal apps > Apps**, select Install or Uninstall, the app version, and a schedule, then select target terminals and review the plan. `Schedule now` means the next maintenance call; a specified date/time means the first maintenance call after that time. Terminal selection can filter by ID or categories such as model and country/region. A plan across selected terminals is scheduling, not evidence every terminal completed the action.
- Certificate install/removal uses the **Certificates** tab, the chosen certificate and target terminals. Both app and certificate actions require the terminal to be turned on and connected to the network to succeed at maintenance. Removal is a consequential terminal change; check the intended app/version, certificate, and target list before scheduling.
- Opening **Settings > Apps** on a terminal requires a passcode and, according to this guide, immediately carries out an app action already scheduled for installation or removal. Checking the Apps menu can therefore trigger a pending change. This page gives no cancellation procedure or per-terminal completion receipt; use the linked deployment/status guidance before treating a scheduled plan as completed.

### Detail locators · 2026-09-15

- **Scope and prerequisite:** opening (lines 15–19) and raw heading “Requirements” (21–30) identify Android hardware, Terminal API/standalone integration scope, uploaded assets, and the Customer Area role statement.
- **App scheduling:** “Install or uninstall apps” (32–62) gives the Ready gate, Install/Uninstall and version selection, immediate/date scheduling semantics, terminal ID/model/region filtering, plan review, and maintenance-call requirement.
- **Certificate scheduling:** “Install or uninstall certificates” (64–81) gives separate tab/action/asset/terminal selection and the same powered/network-connected maintenance condition; it does not state an app-style Ready check.
- **On-device check and trigger:** “Check apps on a terminal” (83–91) gives the passcode route and immediate execution of an already scheduled app change when the Apps menu is opened.

### Related · 2026-09-15

- [[adyen-android-terminals]] — Android terminal app-deployment concept
- [[adyen-terminal-management]] — separate fleet administration and terminal actions
- [[adyen-terminal-api]] — separate POS payment messaging

### Related raw API references · 2026-09-15

The linked upload, app-requirements, profile-deployment, Management API terminal-actions, and maintenance-call guides were not read for this entry; use them as navigation only. This page itself does not specify cancellation or a per-terminal completion protocol.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/android-terminals/deploy-apps/schedule/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/android-terminals/deploy-apps/schedule/2026-09-15|Adyen Customer Area Android app deployment scheduling, fetched 2026-09-15]]
