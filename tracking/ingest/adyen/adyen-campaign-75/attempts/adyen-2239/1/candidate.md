---
title: "Maintain performance | Adyen Docs"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/managing-terminals/maintain-performance"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/managing-terminals/maintain-performance/2026-12-27.md"
  - "adyen/docs/point-of-sale/managing-terminals/maintain-performance/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-management, maintenance, software-updates]
---

## Overview

Adyen’s 2026-12-27 guide covers Terminal API and standalone payment terminals. Maintenance calls normally discover changes. An active WebSocket connection can deliver configuration earlier, while automatic release installation remains tied to the daily reboot (lines 23–26, 36–37, 83–92, 436–437).

## Key takeaways

Keep terminals powered and connected for at least one three-hour interval before restart and powered at restart, normally 6 AM local time. Downloads at reboot need network access. Overnight connectivity is recommended. Busy terminals retry scheduled calls every minute until successful (2026-12-27 lines 45–49, 57, 447–453).

With internet access and WebSockets enabled and connected, pushed changes apply immediately unless the Adyen app must restart. Those changes normally take effect at the next maintenance call. To apply them sooner, start a manual update or include terminalInstructions.adyenAppRestart set to true alongside the changes in a Management API PATCH to /terminalSettings. Only the forced API restart leaves other apps running by design (lines 83–92, 118–139, 146–156).

Configuration retrieved through scheduled calls normally applies at reboot. Exceptions include urgent Adyen restart instructions, immediate Android app installation or removal on Android terminals, and manual updates. Reboot takes about two minutes and release installation can take up to 30 minutes. Background downloading is standard on Android and moves the download earlier (lines 53–57, 108–124, 436–437).

> [!warning] Contradiction
> Conflict in the wiki’s reading of urgent changes. The 2026-10-14 wiki summary of the 2026-09-15 capture described an application restart after the maintenance call. Both 2026-09-15 line 82 and 2026-12-27 line 112 say Adyen instructs the terminal to restart after the call for urgent Adyen changes. Neither limits that instruction to the Adyen app. The separate API option explicitly spares other apps (2026-09-15 line 97, 2026-12-27 lines 128–130).
>
> The 2026-09-15 guide described maintenance-call delivery and restart-hour application with exceptions, and showed the restart flag alone as an optional setting (lines 76–84, 97–120). The 2026-12-27 guide adds internet and active WebSocket conditions for push across cloud, local and standalone use. Pushed changes take effect immediately if no Adyen app restart is needed, otherwise at the next maintenance call unless accelerated manually or through the configuration PATCH. The revised instructions pair the restart flag with changes in that request. The test example changes the active-to-sleep timeout, with no payment cancellation action (lines 80–92, 126–156). The wiki cannot infer a persistent restart policy from that example.
>
> The 2026-09-15 manual procedure gave Admin menu > Config > Update generally (lines 88–93). The 2026-12-27 procedure reserves it for non-Android terminals with the old menu and otherwise gives Settings > Configuration, the Admin & Settings passcode and Update (lines 118–124). Customer Area restart-hour selection of a merchant account, store or terminal changed from optional wording to an explicit step for the admin user (2026-09-15 lines 64–72, 2026-12-27 lines 66–74). Both captures retain busy-call retries, daily reboot, automatic release installation by default, background downloading by default on Android and power and network requirements (2026-09-15 lines 39–55, 329–346, 2026-12-27 lines 41–57, 436–453).

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2026-09-15 webpage snapshot describes scheduled maintenance calls, daily terminal reboots, configuration application and software installation for Terminal API or standalone payment terminals. [[adyen-terminal-management]] is the main operational route; [[adyen-payment-terminals]] is related for model-specific hardware guidance. A scheduled call or update instruction does not prove that a particular terminal received a change, rebooted, installed software, or stayed available.

### Key takeaways · 2026-09-15

- Maintenance calls normally check Adyen's platform for configuration and available software changes rather than installing them. The guide says the default interval is three hours, and a busy terminal postpones the call and retries. Calls do not run during payments or other operations.
- The terminal normally reboots once per 24 hours at its restart hour, defaulting to 6:00 AM in the terminal's timezone, to clear its cache. Configuration changes learned during a call and, when automatic updating is enabled, software updates generally apply at that reboot. The page estimates a reboot at about two minutes and software installation at up to 30 minutes; neither is an availability guarantee.
- Exceptions to restart-hour application include urgent Adyen-initiated changes that trigger an application restart after a maintenance call, immediate Android app install/uninstall, and a manual terminal configuration update. The manual **Config > Update** action fetches configuration and restarts the terminal. A separate `terminalInstructions.adyenAppRestart` Management API setting enables an Adyen-application restart on configuration update without restarting other terminal apps; this is an optional configuration, not the default path.
- Changing the restart hour in Customer Area requires an **admin** user and can be scoped to merchant account, store or terminal after login. Plan it around opening hours and operational events. The examples for `/terminalSettings` are test-environment, library-version-specific illustrations; use the linked current API contract for exact request behavior.
- The guide requires the terminal to be on and network-connected for at least one three-hour maintenance interval before restart hour, and on at restart hour. Network access is also needed when downloading software at reboot. It recommends keeping terminals on and connected overnight; those conditions support the maintenance flow but do not attest to completion or current installed version.

### Detail locators · 2026-09-15

- [[raw/adyen/docs/point-of-sale/managing-terminals/maintain-performance/2026-09-15#Requirements|Requirements]] — Terminal API/standalone scope and maintenance-window preparation (lines 28–35).
- [[raw/adyen/docs/point-of-sale/managing-terminals/maintain-performance/2026-09-15#Maintenance calls|Maintenance calls]] — discovery, timing, busy-terminal retry and payment-operation exclusion (lines 37–47).
- [[raw/adyen/docs/point-of-sale/managing-terminals/maintain-performance/2026-09-15#Rebooting at the restart hour|Rebooting at the restart hour]] — cache, duration, update installation and default local restart time (lines 49–55).
- [[raw/adyen/docs/point-of-sale/managing-terminals/maintain-performance/2026-09-15#Set the restart hour|Set the restart hour]] — admin role, Customer Area scope and setting path (lines 57–72).
- [[raw/adyen/docs/point-of-sale/managing-terminals/maintain-performance/2026-09-15#Configuration changes|Configuration changes]] — normal timing and three exceptions (lines 74–84).
- [[raw/adyen/docs/point-of-sale/managing-terminals/maintain-performance/2026-09-15#Update the configuration manually|Update the configuration manually]] — Admin menu and terminal restart (lines 86–93).
- [[raw/adyen/docs/point-of-sale/managing-terminals/maintain-performance/2026-09-15#Automatic configuration update|Automatic configuration update]] — optional `adyenAppRestart` terminal setting and versioned Management API examples (lines 95–325).
- [[raw/adyen/docs/point-of-sale/managing-terminals/maintain-performance/2026-09-15#Software updates|Software updates]] and [[raw/adyen/docs/point-of-sale/managing-terminals/maintain-performance/2026-09-15#What you need to do|What you need to do]] — default automatic release behavior, background-download qualification, power/network prerequisites (lines 327–346).

### Related · 2026-09-15

- [[adyen]] — provider context and dated website-source catalog.
- [[adyen-terminal-management]] — fleet operation and configuration route.
- [[adyen-payment-terminals]] — model-specific physical terminal guidance.
- [[adyen-terminal-api]] — in-person POS messaging; one integration type within this guide's scope.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/managing-terminals/maintain-performance/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/managing-terminals/maintain-performance/2026-09-15|Maintain performance (fetched 2026-09-15)]]
