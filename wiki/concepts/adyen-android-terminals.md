---
title: "Adyen Android Terminals"
type: concept
category: technology
tags: [adyen, point-of-sale, android-terminals, terminal-apps]
---

## Definition

Adyen-provided Android payment terminals are in-person payment devices that can run Android apps. In the dated Android terminals overview, a payment may be initiated from a POS app on the terminal, a POS app on another device, or an eligible standalone terminal without a POS app. The overview applies to Terminal API and standalone integrations. App availability follows an app-requirements check, upload to Adyen, and distribution to terminals through a schedule, profiles or API requests. The linked guides own exact app, deployment and security conditions. [[source-adyen-docs-point-of-sale-android-terminals]]

## Evidence boundary

The 2026-09-15 overview's terminal-model and Android-version table is a snapshot. It warns that availability differs by region and points to the live Customer Area for regional checks. It does not establish current device or firmware support, app approval, certification, account eligibility, or successful deployment/payment execution. Adyen's merchant-phone Mobile SDK route and [[adyen-android-sdk]] native online-checkout SDK are separate from apps installed on these terminals.

## December 27, 2026 guide revisions

**Profiles.** Matching terminals install profile apps at boarding. For already-boarded terminals, September tied installation to a maintenance call. December says they install or uninstall apps immediately on receiving new profile settings. Saving a profile does not prove immediate receipt. Deploying apps through the API or manually through Customer Area overwrites profile-installed apps on that terminal. September mentioned apps and certificates together, while December’s warning mentions apps. Neither resolves certificate-only deployment. [[source-adyen-docs-point-of-sale-android-terminals-deploy-apps-profiles]]

**Customer Area scheduling.** The earlier wiki summary of the September 15, 2026 Customer Area guide overstated maintenance as the execution rule for all actions. In both captures opening Settings > Apps on the terminal where available immediately executes a pending app installation or removal. In December, Schedule now leaves the exact delay after receipt unclear. A dated app action runs at the first maintenance call after the specified terminal-local time or at the specified time with an active WebSocket connection. The certificate instructions describe immediate action on configuration receipt without those app timing options. Both app and certificate actions require power and network connectivity to succeed. [[source-adyen-docs-point-of-sale-android-terminals-deploy-apps-schedule]]

**Management API scheduling.** The October 14, 2026 wiki summary repeated the September timing section without flagging a discrepancy. That section allowed immediate undated execution or exact dated execution with WebSockets enabled. The September `scheduledAt` row described only maintenance calls, including the next call for an empty value. December specifies immediate undated execution upon receipt of the configuration change. For dated actions the first subsequent terminal-local maintenance call is the general rule. The timing section specifies an active WebSocket connection for exact execution. The app-specific `scheduledAt` row says enabled. The wiki cannot infer an active connection from enablement. [[source-adyen-docs-point-of-sale-android-terminals-deploy-apps-terminal-actions-api]]

September linked app installation and availability to the maintenance call. December’s deployment overview says installation and availability follow immediately after the terminal receives the configuration change. Those events may coincide. This general wording does not settle the timing of scheduled actions. December adds that Verifone Android terminals restart after app installation or uninstallation. [[source-adyen-docs-point-of-sale-android-terminals-deploy-apps]]

**Apps menu.** The wiki finds an unresolved discrepancy across guides on both dates. The general menu guide restricts Apps to S1U2 and S1E2L on software 1.103 or later. The AMS1 manual describes opening Settings > Apps on the terminal to execute a scheduled app installation or removal. Confirm availability before relying on that menu. [[source-adyen-docs-point-of-sale-menu-access]] [[source-adyen-docs-point-of-sale-user-manuals-ams1-user-manual]]

> [!warning] Contradiction
> **SFO1 wired LAN.** The wiki found a reversal in the connection order. September 15 connected the powered dongle to an unpowered terminal before attaching Ethernet. On December 27, start with the terminal uncabled, power the dongle with the supplied adapter, attach Ethernet and only then connect the dongle to the terminal. Leave the second port empty. At LAN shutdown disconnect the dongle from the terminal first and note which USB-C port it used. Use the same port and sequence at every subsequent LAN startup. Incorrect connection order or removing adapter power first can cause repeated restarts. If the terminal restarts unexpectedly or behaves erratically on LAN, check the cables, disconnect the dongle at the terminal first and reconnect in the prescribed order using that port. [[source-adyen-docs-point-of-sale-user-manuals-sfo1-user-manual]]
>
> **P630 airplane mode.** The October 14 wiki overstated the scope of the network changes. September’s steps named Wi-Fi, Bluetooth and cellular. The wiki found that December 27 still mentions cellular in the introduction but the steps only describe disabling Wi-Fi and Bluetooth and restoring their previous connections. The cellular result remains unresolved. These steps do not establish an Ethernet result. Both require Adyen Support to enable the feature. Use the Admin & Settings passcode to reach the toggle under Settings → Network. [[source-adyen-docs-point-of-sale-user-manuals-p630-user-manual]]

The December S1F4Pro manual requires terminal software v1.135.2 or later for the separately ordered Bluetooth base station. The charging base was described as forthcoming. [[source-adyen-docs-point-of-sale-user-manuals-s1f4pro-user-manual]]

For the M450, both versions keep History and Totals under the Transactions passcode. December omits the September New transaction entry. The omission does not establish feature removal or standalone eligibility. [[source-adyen-docs-point-of-sale-user-manuals-m450-user-manual]]

The separate Android terminal catalog lists the SFO1 with Android 13 and directs users to the live Customer Area to check regional availability. Listing alone does not confirm local availability. [[source-adyen-docs-point-of-sale-android-terminals]]

> [!warning] Contradiction
> The wiki found conflicting Apps instructions on both dates. The M450, P630 and S1F4Pro manuals describe opening Settings → Apps with the Admin & Settings passcode to execute scheduled installations or removals. The general menu guide restricts Apps to S1U2 and S1E2L on software 1.103 or later. Availability for the other models remains unresolved. Check before relying on that menu. [[source-adyen-docs-point-of-sale-user-manuals-m450-user-manual]] [[source-adyen-docs-point-of-sale-user-manuals-p630-user-manual]] [[source-adyen-docs-point-of-sale-user-manuals-s1f4pro-user-manual]] [[source-adyen-docs-point-of-sale-menu-access]]

> [!warning] Contradiction
> **Replacing a company theme asset.** The November 7 reference limited MP4 and QuickTime to SFO1 and M450. December 27 permits both formats for every model value except `All`. Both versions limit `idleScreen` and `shopperEngagementScreen` to SFO1 and M450 and retain the 10 MB maximum for other models. The November wiki also overstated the multipart rule. Each capture requires a single file part named `file` and leaves additional non-file parts unspecified. [[source-adyen-api-explorer-management-latest-post-companies-companyid-terminalthemes-id-assets-replace]]

## Sources

- [[source-adyen-api-explorer-management-latest-post-terminals-terminalid-terminalthemes-id-apply]] — 2026-11-07-captured Management API v3 TEST theme apply to one Android terminal by theme and terminal IDs; the terminal must be deployed or boarded, and `200 OK` supplies no on-device confirmation or propagation timing.


- [[source-adyen-api-explorer-management-latest-post-stores-storeid-terminalthemes-id-apply]] — 2026-11-07-captured Management API v3 TEST store theme apply; individual-terminal themes take precedence, the 403 example gives an ownership condition, and 200 has no on-device readback.


- [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-terminalthemes-id-apply]] — 2026-11-07 Management API v3 TEST merchant-level terminal-theme apply; store/terminal overrides remain and `200 OK` gives no device-state readback.


- [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-terminalthemes-id]] — 2026-11-07-captured Management API v3 TEST merchant terminal-theme name/dark-light metadata PATCH; the 200 metadata response does not show asset changes or on-device application.


- [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-terminalthemes]] — 2026-11-07-captured Management API v3 TEST creation of merchant Android-terminal theme metadata: account-unique name and dark/light mode; assets and application follow separately, so `201` does not prove device display.


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-terminalthemes]] — 2026-11-07-captured Management API v3 Test merchant terminal-theme metadata list, with search/pagination and separate detail GET for assets; listing does not prove on-device application.


- [[source-adyen-api-explorer-management-latest-delete-companies-companyid-terminalthemes-id]] — 2026-11-07-captured Management API v3 TEST company terminal-theme DELETE; an in-use theme must first be unapplied, while `204` reports deletion without device-state readback.


- [[source-adyen-api-explorer-management-latest-post-companies-companyid-terminalthemes-unapply]] — 2026-11-07-captured Management API `latest` v3 TEST company theme unapply: resets company assignment toward Adyen default while merchant/store/terminal overrides persist; the theme is not deleted.


- [[source-adyen-api-explorer-management-latest-post-companies-companyid-terminalthemes-id-apply]] — 2026-11-07-captured Management API v3 TEST company-level theme apply by theme ID, subject to merchant/store/terminal overrides; `200` OK has no device readback or propagation timing.


- [[source-adyen-api-explorer-management-latest-patch-companies-companyid-terminalthemes-id]] — 2026-11-07-captured Management API v3 TEST PATCH for theme name and dark/light metadata; it does not describe asset edits or on-device application.


- [[source-adyen-api-explorer-management-latest-delete-companies-companyid-terminalthemes-id-assets]] — 2026-11-07-captured Management API v3 TEST deletion of one company terminal-theme asset selected by theme, type and model; 204 confirms asset deletion without proving device application.


- [[source-adyen-api-explorer-management-latest-post-companies-companyid-terminalthemes-id-assets-replace]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference covers POST /companies/{companyId}/terminalThemes/{id}/assets/replace for replacing an existing company terminal-theme asset by screen type and Android terminal model.


- [[source-adyen-api-explorer-management-latest-post-companies-companyid-terminalthemes]] — 2026-11-07-captured Management API v3 TEST creation of company Android-terminal theme metadata (unique name and dark/light mode); model assets and application/activation follow separately, so a `201` does not prove on-device display.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-terminalthemes-id]] — 2026-11-07-captured Management API v3 TEST read of a company terminal theme and 24-hour tokenized asset URLs; readback does not prove device application.

> [!warning] Contradiction
> The [[source-adyen-api-explorer-management-latest-get-companies-companyid-terminalthemes-id|theme GET reference]] introduction requires the Terminal themes read and write role, but its 403 example names Terminal settings read and write. The captured example does not settle the effective role requirement.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-terminalthemes]] — 2026-11-07-captured Management API v3 TEST paged list of company and associated-merchant terminal-theme metadata; assets require a separate theme-detail GET, and listing does not prove on-device application.


- [[source-adyen-api-explorer-management-latest-patch-companies-companyid-androidapps-id]] — 2026-11-07-captured Management API v3 TEST reference to reprocess an existing company Android app by ID; a successful request does not establish terminal deployment.


- [[source-adyen-api-explorer-management-latest-post-companies-companyid-androidcertificates]] — 2026-11-07-captured Management API v3 TEST company-scoped Android certificate upload reference; the response can identify the uploaded certificate, not its app or device deployment state.


- [[source-adyen-api-explorer-management-latest-post-companies-companyid-androidapps]] — 2026-11-07-captured Management API v3 TEST company-account Android APK upload reference, with a 200 MB limit, Android-files role and third-party-app liability notice; optional app ID readback does not prove processing or device installation.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-androidapps-id]] — 2026-11-07-captured Management API v3 TEST read of one uploaded company Android app's metadata and processing status; terminal installation is a separate action.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-androidcertificates]] — 2026-11-07-captured Management API `latest` v3 TEST company Android-certificate list with optional name/pagination filters and optional `data`; an uploaded-certificate listing is separate from terminal installation or app deployment.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-androidapps]] — 2026-11-07-captured Management API v3 TEST list of company-uploaded Android apps, with version/package filters and processing, error, invalid, ready or archived status; `ready` means signed and converted, while terminal installation uses separate actions.


- [[source-adyen-docs-point-of-sale-user-manuals-s1u2-user-manual]] — S1U2 Android-terminal manual (2026-09-15 snapshot) for on-device software/menu, app-action and unattended kiosk context; physical setup and safety detail belongs in the source and [[adyen-payment-terminals]].


- [[source-adyen-docs-point-of-sale-user-manuals-sfo1-user-manual]] — 2026-12-27 · The December 27, 2026 SFO1 payment terminal manual covers physical setup, network-specific power procedures and terminal boarding, while the separate Android terminal catalog covers Android version and model availability.


- [[source-adyen-docs-point-of-sale-user-manuals-p630-user-manual]] — 2026-12-27 · The December 27, 2026 P630 payment terminal manual covers physical setup, keypad access to on-device menus and default kiosk mode.


- [[source-adyen-docs-point-of-sale-user-manuals-m450-user-manual]] — 2026-12-27 · The 2026-12-27 Adyen M450 payment terminal manual covers physical setup, on-device menus and passcodes, and connection diagnostics.


- [[source-adyen-docs-point-of-sale-user-manuals-ams1-user-manual]] — 2026-12-27 · The 2026-12-27 Adyen AMS1 payment terminal manual covers physical setup, on-device menus and operating modes.


- [[source-adyen-docs-point-of-sale-menu-access]] — 2026-12-27 · Adyen’s 2026-12-27 Menus and passcodes guide covers terminal access controls for Android and Verifone Engage non-Android devices in Terminal API and standalone integrations.


- [[source-adyen-docs-point-of-sale-android-terminals-accessibility-mode]] — 2026-09-15 Adyen Android-terminal accessibility overview for audio guidance and POS-app versus terminal activation routes, with enablement and detailed-guide limits.


- [[source-adyen-docs-point-of-sale-android-terminals-kiosk-mode]] — 2026-12-27 · Adyen’s 2026-12-27 guide covers Customer Area kiosk-mode configuration for unattended Android payment terminals using Terminal API or standalone solutions.


- [[source-adyen-docs-point-of-sale-android-terminals-deploy-apps]] — 2026-12-27 · Adyen’s 2026-12-27 guide covers app deployment to Android payment terminals and restart behavior on Verifone Android terminals.


- [[source-adyen-docs-point-of-sale-android-terminals-start-remote-session]] — Adyen Android-terminal Customer Area remote troubleshooting guide (2026-09-15 snapshot) for operator one-time-code participation, role/WebSocket/software gates, session end and reauthentication.


- [[source-adyen-docs-point-of-sale-android-terminals-scan-barcode-button-scan]] — Adyen 2026-09-15 snapshot of scan-button Customer Area enablement on four named Android scanner models, on-terminal app text input, and optional Support-enabled keyboard events.


- [[source-adyen-docs-point-of-sale-android-terminals-scan-barcode]] — Adyen barcode-scanning overview captured 2026-09-15 for four named Android scanner models, button versus single/batch Terminal API paths, and model-specific symbology matrix; detailed session and configuration rules remain in linked guides.


- [[source-adyen-docs-point-of-sale-android-terminals-deploy-apps-schedule]] — 2026-12-27 · The 2026-12-27 Adyen guide covers scheduling app and certificate installation or removal through the Customer Area on Android payment terminals.


- [[source-adyen-docs-point-of-sale-android-terminals-accessibility-mode-accessibility-from-pos]] — 2026-09-15 Adyen Android-terminal guide to Support-enabled, per-payment Terminal API accessibility mode requested by a POS app through Base64 `Operation` data; includes model/software and feature limits.


- [[source-adyen-docs-point-of-sale-android-terminals-scan-barcode-single-session]] — Adyen 2025-04-24 guide captured 2026-09-15 for one-scan Terminal API Admin sessions on named Android scanner terminals, response/cancel handling, and conflicting request examples.


- [[source-adyen-docs-point-of-sale-android-terminals-accessibility-mode-accessibility-from-terminal]] — 2026-09-15 Adyen terminal-side audio-accessibility guide for model/software gates, activation methods, PIN-screen and headphone limits, and payment/language exclusions.


- [[source-adyen-docs-point-of-sale-android-terminals-deploy-apps-profiles]] — 2026-12-27 · Adyen’s 2026-12-27 Customer Area guide covers automatic app deployment to Android payment terminals using Android profiles.


- [[source-adyen-docs-point-of-sale-android-terminals-themes]] — 2026-12-27 · Adyen’s 2026-12-27 guide covers Android payment terminal themes through the Customer Area and Management API for Terminal API and standalone integrations.


- [[source-adyen-docs-point-of-sale-android-terminals-app-requirements]] — 2026-12-27 · Adyen’s 2026-12-27 guide covers app requirements and testing on Android payment terminals in Terminal API or standalone solutions, including WebView permissions on Verifone terminals.


- [[source-adyen-docs-point-of-sale-android-terminals-scan-barcode-batch-session]] — Adyen batch-scanner Terminal API Admin and event-notification guide (2025-08-19 modified; 2026-09-15 capture) for four named Android scanner models.


- [[source-adyen-docs-point-of-sale-user-manuals-s1e4pro-user-manual]] — 2026-09-15 S1E4Pro Android-terminal device manual for first setup, Apps menu action, kiosk and Support-enabled airplane modes; current availability and app permissions require separate verification.


- [[source-adyen-docs-point-of-sale-android-terminals-deploy-apps-upload]] — Adyen Android-terminal APK and optional certificate upload guide captured 2026-09-15, covering Customer Area and Management API roles, signed files, processing states, device/size limits and automatic app deletion; upload precedes separate installation.


- [[source-adyen-docs-point-of-sale-user-manuals-s1e2l-user-manual]] — S1E2L device manual (2026-09-15 snapshot) for first boarding, network/SIM caveat, physical inspection, battery return hazard, menus and operating modes.


- [[source-adyen-docs-point-of-sale-user-manuals-s1f4pro-user-manual]] — 2026-12-27 · The December 27, 2026 S1F4Pro Android terminal manual covers device setup and connection checks for standalone and POS-integrated use.


- [[source-adyen-docs-point-of-sale-user-manuals-s1e-user-manual]] — S1E/S1E Barcode user manual (2026-09-15 snapshot) for device inspection, first setup, connectivity, battery/cable care, menus and support routes.


- [[source-adyen-docs-point-of-sale-user-manuals-s1f2-user-manual]] — 2026-09-15 S1F2/S1F2L device manual for physical inspection, initial store confirmation, network and power care, menus, and passcode boundaries.


- [[source-adyen-docs-point-of-sale-android-terminals-deploy-apps-terminal-actions-api]] — 2026-12-27 · Adyen’s 2026-12-27 Management API guide covers scheduling app and certificate deployment on Android payment terminals and checking the status of actions you planned.


- [[source-adyen-docs-point-of-sale-android-terminals]] — Adyen website overview fetched 2026-09-15; Android terminal identity, integration scope, app-deployment routes, model table and regional warning.
