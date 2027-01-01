---
title: "Adyen Terminal Management"
type: concept
category: technology
tags: [adyen, point-of-sale, management-api, terminal-management]
---

## Definition

Adyen terminal management uses the Management API or Customer Area to administer a physical terminal fleet. The API overview covers ordering, assigning and configuring terminals and scheduling actions. Staff board a configured device after delivery. Fleet administration differs from [[adyen-terminal-api]] payment messaging. The automation overview also includes store creation and updates in its live rate tables. See [[adyen-pos-store-management]] for store operations. [[source-adyen-docs-point-of-sale-automating-terminal-management]]

## Operational boundary

Management API requests need an API credential, API key and operation-specific roles. A cloud Terminal API integration may reuse its API key subject to those roles. The earlier wiki summary of the September 15 automation guide grouped live limits too broadly. In both captures, each combined limit applies across the rows under its own caption. Terminal reassignment has its own limit of 160 requests per minute. Only the other listed endpoints under `/terminals` share that group’s 2,000 requests per minute. For example, the store-level terminal logo PATCH shares the store-level 160-request limit. December also lists a combined 210 requests per rolling 60 seconds for the two Android theme asset POST operations at company level and a separate combined limit of 210 at merchant level. These limits are indicative and can change. This overview cannot establish account eligibility, device status or payment execution. [[source-adyen-docs-point-of-sale-automating-terminal-management]]

> [!warning] Applying settings and assigning terminals
> Newly ordered devices apply settings at boarding. For existing terminals, December requires internet access. With an enabled, active WebSocket connection most changes arrive and apply immediately. Pushed changes requiring an Adyen app restart normally apply at the next maintenance call. Without an active connection, scheduled configuration downloads normally apply at reboot. The default call interval is three hours. Busy terminals defer a call and retry every minute. A manual update downloads the configuration and restarts the terminal. Android app installation and removal can occur immediately on receipt of the change. [[source-adyen-docs-point-of-sale-automating-terminal-management-configure-terminals-api]] [[source-adyen-docs-point-of-sale-managing-terminals-maintain-performance]]
>
> The October 14, 2026 wiki summary of the September maintenance guide incorrectly limited urgent restart instructions to the app. On both dates, Adyen can instruct the terminal to restart after the call for urgent changes. For an app-only restart, September showed the flag alone. December requires WebSockets enabled and an active connection to Adyen. Include `terminalInstructions.adyenAppRestart` set to true alongside the changes in the same Management API `PATCH /terminalSettings`. On receipt of the changes, the terminal restarts the Adyen app and leaves other apps running. [[source-adyen-docs-point-of-sale-managing-terminals-maintain-performance]]
>
> Before moving a boarded terminal, verify active payment methods at the destination store or merchant account. December says reassignment fails without them. Immediate removal of the old configuration requires WebSockets enabled before reassignment with an active connection, or a manual configuration update afterward. Otherwise it remains until the maintenance call. Removal does not prove receipt of the new configuration or successful reboarding. Keep it powered with stable internet. The temporary `reassignmentInProgress` status resolves on receipt of the new configuration. Board again when prompted. [[source-adyen-docs-point-of-sale-managing-terminals-assign-terminals]]

**Menu access.** December requires company-specific passcodes and limits standalone menu options to terminals with a built-in printer. If merchants do not replace historical defaults with unique company-level codes, Adyen replaces them. Merchants must retrieve the new codes and distribute them to stores. [[source-adyen-docs-point-of-sale-menu-access]]

**Release selection.** Both captures specify Android 1.130 patch maintenance until September 2026 without naming a day. The earlier wiki summary incorrectly extended it through September. Of the manual update choices 1.126, 1.130 and 1.133, only 1.133 had a stated maintenance window extending beyond December 27, to the end of February 2027. [[source-adyen-docs-point-of-sale-firmware-release-notes]]

## December 27, 2026 guide revisions

For the 2026 peak season, the December guide lists automatic terminal software rollout pauses of November 23–December 6, 2026 and December 21, 2026–January 3, 2027. It also describes an optional November 2, 2026–January 10, 2027 pause through the account manager. The 2025-season guide contains a reversed date range. The new schedule does not resolve the intended earlier dates. [[source-adyen-docs-industries-peak-season-in-person-payments]]

> [!warning] Contradiction
> The November wiki summaries missed an Android exception. In both November and December 27 Management v3 TEST company settings GET and PATCH and merchant-store settings GET, Wi-Fi profiles require `authType`, `bssType`, `ssid` and `wsec`. The tables mark `hiddenSsid` optional but explicitly require the field on Android. Specifying it does not require setting it to true. [[source-adyen-api-explorer-management-latest-get-companies-companyid-terminalsettings]] [[source-adyen-api-explorer-management-latest-patch-companies-companyid-terminalsettings]] [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-stores-reference-terminalsettings]]
>
> The November wiki also called every merchant PATCH 200 field optional. Both versions have optional top-level settings but require fields within supplied objects, including `brand` and `currencies` within a surcharge configuration. The November 7 wiki generalized the merchant GET warning to unreferenced refunds overall. Both captures warn the reader of full liability for losses from fraudulent or duplicate unreferenced refunds. They do not allocate that liability between a platform and a merchant. [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-terminalsettings]] [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-terminalsettings]]

The November 7 wiki overstated what store settings readback can show. Both captures restrict receiving or updating `connectivity.simcardStatus` to terminal level on cellular-capable models. For a credential-scoped fleet listing, see `GET /terminals`. [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-stores-reference-terminalsettings]] [[source-adyen-api-explorer-management-latest-get-terminals]]

> [!warning] Contradiction
> **Terminal settings.** For Management v3 TEST store settings, the November 7 wiki summaries of PATCH by store reference and GET by store ID omitted the Android exception. Both store PATCH summaries described the 200 response too generally, even where the summaries had identified nested request requirements. The PATCH by store ID summary already recorded the Android exception. In both November 7 and December 27 captures, optional top-level settings can contain required fields. A surcharge configuration requires `brand` and `currencies`. A Wi-Fi profile requires `authType`, `bssType`, `ssid` and `wsec`. Android requires the `hiddenSsid` field despite the optional marker, without requiring a value of true. [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-stores-reference-terminalsettings]] [[source-adyen-api-explorer-management-latest-get-stores-storeid-terminalsettings]] [[source-adyen-api-explorer-management-latest-patch-stores-storeid-terminalsettings]]
>
> The November terminal GET summary assigned liability to the merchant. Both captures warn the reader of full liability for losses from fraudulent or duplicate unreferenced refunds without allocating it between merchant and platform. SIM status applies at terminal level on cellular-capable models. The November 7, 2026 terminal PATCH summary said activation alone does not enable cellular networking. Both captures say `ACTIVATED` means the SIM is active and you may still need to enable cellular connectivity in the terminal’s Network settings. [[source-adyen-api-explorer-management-latest-get-terminals-terminalid-terminalsettings]] [[source-adyen-api-explorer-management-latest-patch-terminals-terminalid-terminalsettings]]
>
> **Theme assets.** November 7 limited MP4 and QuickTime to SFO1 and M450. December 27 allows those formats for every model value except `All` on the company and merchant asset additions and merchant replacement below. The separate `idleScreen` and `shopperEngagementScreen` restrictions still limit those screens to SFO1 and M450. [[source-adyen-api-explorer-management-latest-post-companies-companyid-terminalthemes-id-assets]] [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-terminalthemes-id-assets]] [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-terminalthemes-id-assets-replace]]

## Sources

- [[source-adyen-api-explorer-management-latest-post-terminals-terminalid-terminalthemes-unapply]] — 2026-11-07-captured Management API v3 TEST reference for resetting one deployed or boarded Android terminal's theme assignment to a higher-level custom or default theme without deleting the theme; `200` also covers no direct custom assignment.


- [[source-adyen-api-explorer-management-latest-post-stores-storeid-terminalthemes-unapply]] — 2026-11-07-captured Management API v3 TEST store-theme unapply: remove the store assignment without deleting the theme; Android terminals inherit a higher-level/default theme except where individually themed, and `200` does not prove on-device propagation.


- [[source-adyen-api-explorer-management-latest-delete-merchants-merchantid-terminalthemes-id]] — 2026-11-07-captured Management API v3 TEST reference for merchant terminal-theme deletion, including the in-use unapply prerequisite.


- [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-terminalthemes-unapply]] — 2026-11-07-captured Management API v3 TEST merchant terminal-theme unapply; restores company/default fallback subject to store and terminal overrides without deleting the theme.


- [[source-adyen-api-explorer-management-latest-delete-merchants-merchantid-terminalthemes-id-assets]] — 2026-11-07 Management API v3 TEST deletion of one merchant terminal-theme asset by required type/model, with logo-owner edit restriction; 204 deletion does not establish on-device display.


- [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-terminalthemes-id-assets-replace]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference covers POST /merchants/{merchantId}/terminalThemes/{id}/assets/replace for replacing an existing merchant terminal-theme asset identified by `type` and `model`.


- [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-terminalthemes-id-assets]] — 2026-12-27 · The December 27, 2026 Management API v3 TEST reference covers POST /merchants/{merchantId}/terminalThemes/{id}/assets for adding an image or video to a merchant account’s terminal theme.


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-terminalthemes-id]] — 2026-11-07-captured Management API v3 TEST merchant terminal-theme read, with theme metadata and tokenized asset CDN URLs valid for 24 hours; readback does not establish on-device display.

> [!warning] Contradiction
> This GET reference's access instructions name `Management API - Terminal themes read and write`, while its 403 example names `Management API - Terminal settings read and write`. The capture does not settle the enforced role. [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-terminalthemes-id]]


- [[source-adyen-api-explorer-management-latest-post-companies-companyid-terminalthemes-id-assets]] — 2026-12-27 · December 27, 2026 Management API v3 TEST reference for POST /companies/{companyId}/terminalThemes/{id}/assets to add an image or video to a company-owned terminal theme.


> [!warning] Contradiction
> The store terminal-settings PATCH Wi-Fi table labels `eapIntermediateCert` for TLS, while its PEAP request and response examples include it. The capture does not settle when the field is accepted. [[source-adyen-api-explorer-management-latest-patch-stores-storeid-terminalsettings]]


- [[source-adyen-api-explorer-management-latest-patch-stores-storeid-terminalsettings]] — 2026-12-27 · The December 27, 2026 Adyen Management API v3 TEST reference for PATCH /stores/{storeId}/terminalSettings covers store-level terminal configuration and restoration of inherited values, subject to individual-terminal overrides.


- [[source-adyen-api-explorer-management-latest-patch-terminals-terminalid-terminalsettings]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 Test reference covers PATCH /terminals/{terminalId}/terminalSettings for updating one payment terminal’s settings.

> [!warning] Contradiction
> This reference describes `eapIntermediateCert` as an EAP TLS field, while its PEAP request and response examples include it. The snapshot does not settle PEAP validation. [[source-adyen-api-explorer-management-latest-patch-terminals-terminalid-terminalsettings]]


- [[source-adyen-api-explorer-management-latest-patch-terminals-terminalid-terminallogos]] — 2026-11-07-captured Management API v3 TEST terminal-logo PATCH; Base64 data updates one terminal logo, while an empty value restores higher-level inheritance.


- [[source-adyen-api-explorer-management-latest-get-terminals-terminalid-terminallogos]] — 2026-11-07-captured Management API v3 TEST read of one terminal's configured logo by terminal ID, with optional Base64 image data and Live rate-limit notice; readback does not prove on-device display or payment readiness.


- [[source-adyen-api-explorer-management-latest-get-terminals-terminalid-terminalsettings]] — 2026-12-27 · The December 27, 2026 Adyen Management API v3 TEST reference for GET /terminals/{terminalId}/terminalSettings describes reading one terminal’s configured settings and the additional role needed for sensitive settings.


- [[source-adyen-api-explorer-management-latest-get-stores-storeid-terminalsettings]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference for GET /stores/{storeId}/terminalSettings describes reading store-level terminal settings by store ID, subject to individual terminal overrides.


- [[source-adyen-api-explorer-management-latest-get-stores-storeid-terminallogos]] — 2026-11-07-captured Management API v3 TEST GET for a store's model-specific terminal logo; optional Base64 `data` is subject to an individual-terminal override, and readback does not prove on-device display.


- [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-terminalsettings]] — 2026-12-27 · The 2026-12-27 Adyen Management API latest v3 TEST reference documents PATCH /merchants/{merchantId}/terminalSettings for updating merchant-level payment terminal settings subject to store and individual terminal overrides.

> [!warning] Contradiction
> The earlier wiki described `eapIntermediateCert` as exclusive to TLS. The November 7 and December 27 merchant PATCH tables describe it for TLS without expressly prohibiting PEAP. Both include it in PEAP request and HTTP 200 examples. Neither resolves PEAP acceptance or requirements. [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-terminalsettings]]


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-terminallogos]] — 2026-11-07-captured Management API v3 TEST read of a merchant-account terminal logo by required model; optional Base64 image data remains subject to store or terminal override and does not prove on-device display.


- [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-stores-reference-terminalsettings]] — 2026-12-27 · The December 27, 2026 Adyen Management API v3 TEST reference documents PATCH /merchants/{merchantId}/stores/{reference}/terminalSettings for updating payment terminal settings by merchant account and store reference.


- [[source-adyen-api-explorer-management-latest-patch-stores-storeid-terminallogos]] — 2026-11-07-captured Management API v3 TEST PATCH for a store and one terminal model's logo; individual-terminal override and higher-level inheritance apply, while a 200 configuration response does not prove on-device display.


- [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-stores-reference-terminallogos]] — 2026-11-07-captured Management API v3 TEST reference for updating a store's terminal logo by merchant ID and store reference; empty logo data restores higher-level inheritance.


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-stores-reference-terminallogos]] — 2026-11-07-captured Management API v3 Test reference for reading a store-reference terminal logo by model, with optional Base64 data and a 204 no-content success; individual-terminal logos can override the store logo.


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-stores-reference-terminalsettings]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference documents GET /merchants/{merchantId}/stores/{reference}/terminalSettings for reading store terminal settings by merchant account ID and store reference.


- [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-terminallogos]] — 2026-11-07-captured Management API v3 TEST reference for updating one merchant terminal-model logo, including lower-level overrides and empty-value restoration of company inheritance.


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-terminalsettings]] — 2026-12-27 · The December 27, 2026 Adyen Management API v3 TEST reference describes GET /merchants/{merchantId}/terminalSettings for reading merchant-level payment terminal settings subject to store or terminal overrides.


- [[source-adyen-api-explorer-management-latest-patch-companies-companyid-terminallogos]] — 2026-11-05-captured Management API v3 TEST PATCH for one company terminal model's logo; lower-level logos can override it, empty image data restores PSP inheritance, and `200` readback does not prove on-device application.


- [[source-adyen-api-explorer-management-latest-patch-companies-companyid-terminalsettings]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference documents PATCH /companies/{companyId}/terminalSettings for updating company-level payment terminal settings subject to lower-level overrides.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-terminallogos]] — 2026-11-05-captured Management API v3 Test read of a company-level terminal logo by model; optional Base64 `data` is subject to merchant/store/terminal overrides and does not prove on-device display.


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-terminalproducts]] — 2026-11-05-captured Management API v3 TEST merchant-account terminal-product catalog read, with required country and ordering role; listing is separate from ordering and device readiness.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-terminalsettings]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference documents GET /companies/{companyId}/terminalSettings for reading company terminal settings subject to lower-level overrides.


- [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-terminalorders-orderid-cancel]] — 2026-11-05-captured Management API v3 TEST merchant-path terminal-products-order cancellation, limited to `Placed` orders; `200` describes `Cancelled` order readback, while `204` has no content, and neither proves shipment, refund or device readiness.


- [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-terminalorders-orderid]] — 2026-11-05-captured Management API v3 TEST PATCH for a merchant terminal products order: Placed-only updates, complete replacement when changing items, and 200 order detail or 204 no-content success; neither establishes shipment or device readiness.


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-terminalorders]] — 2026-11-05-captured Management API v3 TEST merchant terminal-order list with status/reference filters, optional order data, and a 204 no-content response; readback does not prove delivery, boarding, or payment readiness.


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-terminalorders-orderid]] — 2026-11-05-captured Management API `latest` Test v3 merchant terminal-order read: 200 order details or 204 with no content; optional order status and tracking fields are not delivery or device-readiness proof.


- [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-terminalorders]] — 2026-11-05-captured Management API v3 test merchant terminal-product order reference with 200 representation or 204 no-content success; test calls create no actual test-terminal orders, and a returned order is not shipment, boarding or payment proof.


- [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-shippinglocations]] — 2026-11-05-captured Management API v3 TEST merchant shipping-location creation for later terminal orders, requiring Terminal ordering read/write; 200/204 is not order or delivery proof.

> [!warning] Contradiction
> The phone-number table specifies 10–14 digits with an optional `+` prefix, but the request example has spaces and the response example omits them. The capture does not settle acceptance or normalization. [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-shippinglocations]]


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-shippinglocations]] — 2026-11-05-captured Management API v3 TEST merchant shipping-location list for terminal orders, with live rate-limit qualification; readback does not place or deliver an order.


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-billingentities]] — 2026-11-05-captured Management API v3 Test, role-gated merchant billing-entity list for later terminal orders; optional `data` or a `204` supplies no order or delivery proof.


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-terminalmodels]] — 2026-11-05-captured Management API v3 TEST merchant terminal-model lookup with ordering-read roles and a Live rate-limit notice; optional model-list readback supplies IDs for later queries, not order, inventory or device-readiness proof.


- [[source-adyen-api-explorer-management-latest-post-companies-companyid-terminalorders-orderid-cancel]] — 2026-11-05-captured Management API v3 TEST cancellation of a company-path terminal products order only while `Placed`; a successful response reports `Cancelled`, with Live rate-limit notice and no shipping, refund or device-state proof.

> [!warning] Contradiction
> The response schema calls for two-letter ISO country codes in billing/shipping addresses, but the `200` example uses `"Netherlands"` for both. Treat sample address values as illustrative. [[source-adyen-api-explorer-management-latest-post-companies-companyid-terminalorders-orderid-cancel]]


- [[source-adyen-api-explorer-management-latest-patch-companies-companyid-terminalorders-orderid]] — 2026-11-05-captured Management API v3 TEST PATCH for a company terminal products order: updates are Placed-only, and changing items replaces the entire array; 200 returns order details, not shipment or device-readiness proof.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-terminalorders-orderid]] — 2026-11-05-captured Management API `latest` Test v3 read of a company terminal-products order, with optional status, tracking, product, billing and shipping details; order readback does not prove delivery or device readiness.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-terminalorders]] — 2026-11-05-captured Management API v3 TEST company terminal-order list with status/reference filters and optional order data; readback does not prove shipment delivery, device boarding, or payment readiness.


- [[source-adyen-api-explorer-management-latest-post-companies-companyid-terminalorders]] — 2026-11-05-captured Management API v3 test reference for creating a company terminal-product order, with optional request/response fields and a test endpoint that does not create actual test-terminal orders; a returned order is not shipment, boarding or payment proof.


- [[source-adyen-api-explorer-management-latest-post-companies-companyid-shippinglocations]] — 2026-11-05-captured Management API v3 TEST company shipping-location creation for later terminal orders, requiring Terminal ordering read/write; Live rate limits are noted, and location creation is not order or delivery proof.

> [!warning] Contradiction
> This reference describes contact phone numbers as 10–14 digits with an optional `+` prefix, but its request and response examples include spaces. The example does not settle validation. [[source-adyen-api-explorer-management-latest-post-companies-companyid-shippinglocations]]


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-shippinglocations]] — 2026-11-05-captured Management API v3 TEST company and merchant shipping-location list for terminal orders, with live rate-limit qualification; listing does not place or deliver an order.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-billingentities]] — 2026-11-05-captured Management API v3 Test read of company and associated merchant billing entities for terminal ordering; an optional `data` readback supplies possible `billingEntityId` values but does not place an order or prove delivery.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-terminalproducts]] — 2026-11-05-captured Management API v3 TEST country-specific company terminal-product catalog read, with ordering-role and live rate-limit notes; listing does not place an order or prove device readiness.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-terminalmodels]] — 2026-11-05-captured Management API v3 TEST company terminal-model lookup with ordering-read roles and a Live rate-limit notice; optional model-list readback supplies IDs for later queries, not order, inventory or device-readiness proof.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-terminalactions-actionid]] — 2026-11-05-captured Management API v3 TEST GET of one company terminal action by action ID, with action type, reported status, schedule/confirmation times and result fields; live requests have rate limits. Readback is not a new action or payment-readiness proof.


- [[source-adyen-api-explorer-management-latest-get-companies-companyid-terminalactions]] — 2026-11-05-captured Management API `latest` Test v3 company terminal-action list; excludes Adyen-scheduled actions, supports type/status filters and pagination, and returns action status rather than device or payment proof.


- [[source-adyen-api-explorer-management-latest-post-terminals-terminalid-reassign]] — 2026-11-05-captured Management API v3 TEST terminal reassignment reference for company, merchant, merchant inventory, or store destinations; merchant assignment requires an explicit inventory flag, and 200 has no device-state readback.


- [[source-adyen-api-explorer-managementnotification-latest-post-terminalsettings-modified]] — 2026-09-15-captured Management notification for completed terminal-settings update request, with optional resource IDs and updater source; the event does not show settings or prove on-device application.


- [[source-adyen-api-explorer-managementnotification-latest-post-terminalboarding-triggered]] — 2026-09-15-captured terminalBoarding.triggered successful-boarding notification contract; webhook acceptance is separate from device configuration or payment readiness.


- [[source-adyen-api-explorer-managementnotification-latest-post-terminalassignment-completed]] — 2026-09-15-captured `ManagementNotification/latest` terminal reassignment-completed event with account, terminal and originating-request IDs, optional store IDs, and `2xx` receiver acceptance separate from device boarding.


- [[source-adyen-api-explorer-managementnotification-latest-overview]] — 2026-09-15-captured Management Webhooks v3 overview listing terminal assignment, boarding-result and settings events alongside other account events; catalog listing is not terminal readiness proof.


- [[source-adyen-api-explorer-postfmapi-latest-post-getterminalsunderaccount]] — 2026-09-15-captured deprecated POS Terminal Management API v1 test-server list for company, merchant and store terminal assignments; in-store means ready to board or boarded, not operational readiness.


- [[source-adyen-api-explorer-postfmapi-latest-post-getterminaldetails]] — 2026-09-15-captured deprecated POS Terminal Management v1 TEST detail lookup for terminal identity and assignment/boarding indicators; fleet fields do not prove payment readiness.


- [[source-adyen-api-explorer-postfmapi-latest-post-getstoresunderaccount]] — 2026-09-15-captured deprecated POS Terminal Management API v1 TEST company/merchant store-list reference with store status and assigned-terminal IDs; it does not prove terminal readiness.


- [[source-adyen-api-explorer-postfmapi-latest-post-findterminal]] — 2026-09-15-captured deprecated POS Terminal Management API v1 TEST assignment lookup for terminal company/merchant/store, with merchant-inventory boarding distinction and 2025 support-stop notice.


- [[source-adyen-api-explorer-postfmapi-latest-post-assignterminals]] — 2026-09-15-captured, deprecated POS Terminal Management API v1 TEST assignment reference for merchant/store/company-inventory moves and per-terminal asynchronous results; use the separate Management API for current fleet automation.


- [[source-adyen-api-explorer-postfmapi-latest-overview]] — 2026-09-15-captured deprecated POS Terminal Management API v1 catalog for terminal/store lookup and assignment, with legacy authentication, endpoint/version details and Management API migration direction.


- [[source-adyen-api-explorer-management-latest-post-terminals-scheduleactions]] — 2026-09-15-captured Management API v3 TEST terminal-action scheduling reference for one action, at most 100 terminal IDs, store-assignment condition and per-terminal scheduling result; `totalScheduled` is not device-execution proof.


- [[source-adyen-api-explorer-management-latest-get-terminals]] — 2026-12-27 · The 2026-12-27 Management API v3 test-server GET /terminals reference covers credential-scoped fleet listings, assignment states and NYC1 firmware reporting.


- [[source-adyen-docs-point-of-sale-firmware-release-notes]] — 2026-12-27 · Adyen’s 2026-12-27 POS release notes cover physical terminal software and the separate mobile iOS SDK, Android SDK and Android Payments app release histories.


- [[source-adyen-docs-industries-peak-season-in-person-payments]] — 2026-12-27 · Adyen’s 2026-12-27 peak-season in-person payments guide covers terminal fleet and Mobile readiness, including terminal software planning for the 2026 holiday season.


- [[source-adyen-docs-point-of-sale-menu-access]] — 2026-12-27 · Adyen’s 2026-12-27 Menus and passcodes guide covers terminal access controls for Android and Verifone Engage non-Android devices in Terminal API and standalone integrations.


- [[source-adyen-docs-point-of-sale-managing-terminals-customize-terminals]] — Adyen Customer Area terminal-customization overview captured 2026-09-15, routing display, receipt, feature, and setting-level topics to detailed guides.


- [[source-adyen-docs-point-of-sale-managing-terminals-assign-terminals]] — 2026-12-27 · Adyen’s 2026-12-27 Customer Area guide covers initial assignment and reassignment of Terminal API and standalone payment terminals.


- [[source-adyen-docs-point-of-sale-release-updating-manual-deployment]] — 2026-09-15 Customer Area guide for manually scheduling LTS terminal-software pilots and fleet batches, distinguishing plan approval, per-device status, and newly boarded default versions.


- [[source-adyen-docs-point-of-sale-managing-terminals-board-terminal]] — Adyen physical terminal boarding guide captured 2026-09-15 for assignment-before-boarding, manual versus eligible OTP flow, payment-method/software/role gates and old-store reassignment risk.


- [[source-adyen-docs-point-of-sale-managing-terminals-maintain-performance]] — 2026-12-27 · The 2026-12-27 Adyen maintenance guide explains when Terminal API and standalone payment terminals apply configuration changes and release updates.


- [[source-adyen-docs-point-of-sale-release-updating]] — 2026-09-15 Adyen terminal-software update strategy for automatic monitored rollout, Adyen-approved manual LTS releases, and beta participation across Terminal API and standalone terminals; planned dates are snapshot-only and the page does not prove a device's installed version.


- [[source-adyen-docs-point-of-sale-automating-terminal-management-configure-terminals-api]] — 2026-12-27 · The 2026-12-27 Adyen Management API guide covers POS terminal settings and standby logos at company, merchant, store and terminal levels.


- [[source-adyen-docs-point-of-sale-managing-terminals-order-terminals]] — 2026-12-27 · Adyen’s December 27, 2026 Customer Area guide covers physical terminal orders, returns and Terminal Replacement Service requests for in-person payments.


- [[source-adyen-docs-point-of-sale-managing-terminals]] — 2026-09-15 Adyen terminal-fleet navigation overview for ordering, store assignment before boarding, inspection cadence, operational topics and API-administration routes; detailed procedures and current eligibility require separate evidence.


- [[source-adyen-docs-point-of-sale-automating-terminal-management-assign-terminals-api]] — 2026-09-15 Adyen Management API guide for terminal reassignment, account/inventory states, boarding boundary, required roles, asynchronous response, and assignment-complete webhook.


- [[source-adyen-docs-point-of-sale-automating-terminal-management-order-terminals-api]] — 2026-09-15 Management API guide to company/merchant terminal and accessory orders, prerequisite IDs, live-only creation, and Placed-only order changes.


- [[source-adyen-docs-point-of-sale-automating-terminal-management]] — 2026-12-27 · Adyen’s 2026-12-27 POS Management API overview covers terminal fleet automation, credential roles and live endpoint rate limits.
