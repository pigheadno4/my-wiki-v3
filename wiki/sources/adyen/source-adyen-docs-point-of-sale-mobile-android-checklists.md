---
title: "Get-started and go-live checklists for Android | Adyen Docs"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/mobile-android/checklists"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/point-of-sale/mobile-android/checklists/2026-12-27.md"
  - "adyen/docs/point-of-sale/mobile-android/checklists/2026-09-15.md"
tags: [adyen, point-of-sale, mobile-pos, android, go-live, checklist]
---

## Overview

Adyen’s 2026-12-27 Android Mobile checklists cover building, testing and launching an SDK-enabled POS app for Tap to Pay, card readers or both, or using the Adyen Payments app for Tap to Pay. Geographic availability can differ. Adyen says these solutions do not replace traditional terminals (lines 19–27).

## Key takeaways

Check market, payment method, feature and Android device support. Ask Support to enable the test account. Order a test card if needed and a test NYC1 for the reader route. Build and test with a supported device and Terminal API-integrated POS app. Adyen recommends warm-up for SDK integrations (lines 27–51).

Arrange the contract addendum and pricing, request live configuration from Support and follow the matching credential and code instructions. Plan software updates. Each SDK version expires after six months. Implement the diagnosis request to check installed SDK expiry per device (lines 55–97).

Separate test and live readers, label test readers clearly and never connect a live reader to a POS app version using the test environment. Run live penny tests. For readers, penny-test one from each batch before distributing that batch to stores. Prepare staff for transactions, errors and applicable hardware (lines 99–103).

The optional NYC1 dock requires Adyen’s separately ordered regional adapter, compatible SDK and reader firmware, connection status displays and regular dock firmware checks and updates (lines 105–126).

> [!info] Documentation changes
> On 2026-09-15, Adyen called for live penny tests and staff preparation without specifying reader separation or batch sampling (lines 99–101). On 2026-12-27, both steps remain. Reader integrators must also separate test and live readers, clearly label test readers, never connect a live reader to a POS app version using the test environment and penny-test one reader from each batch before distributing that batch to stores (lines 99–103). The captures do not establish when these instructions took effect.
>
> The earlier wiki overstated three points in its summary of 2026-09-15. It described obtaining an enabled test account and a live account as checklist steps. Both 2026-09-15 and 2026-12-27 direct newcomers to set up a test account and apply for a live account, and integrators to ask Support for test enablement and live configuration. Neither establishes approval or completed configuration (lines 29–33 and 55–61 in each). The wiki named the function warmUp. Both captures recommend a warm-up function for SDK integrations without specifying a callable identifier, and both direct all integrators to test their solution (lines 49–51 in each). The wiki also said linked requirements pages contain exact supported versions and regions. Both captures distinguish market, payment-method and feature support from Android hardware and software requirements (lines 21–27 in each). The dock requires specific SDK and reader firmware versions (2026-09-15, line 116 and 2026-12-27, line 118). Neither checklist supplies those values or verifies the linked pages’ contents.
>
> Line 27 changes only the link format. The live credential branches remain unchanged (2026-09-15 and 2026-12-27, lines 75–97 in each), as do the optional dock instructions (2026-09-15, lines 103–126 and 2026-12-27, lines 105–128).

## Related

- [[adyen]] · [[adyen-mobile-pos]] · [[adyen-mobile-card-readers]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's Android Mobile POS checklists, captured 2026-09-15, separate build/test preparation from live-account, contract, credential, software-maintenance and penny-test steps. They cover merchant Android mobile devices using either an SDK-enabled POS app for Tap to Pay and/or NYC1 card reader, or the separate Adyen Payments app for Tap to Pay. Adyen says these Mobile solutions do not yet replace traditional terminals at feature parity and that geographic availability can differ by solution. This is a checklist, not evidence that any account, device, app, reader, transaction, or live rollout passed a gate. See [[adyen]], [[adyen-mobile-pos]], and [[adyen-mobile-card-readers]].

### Key takeaways · 2026-09-15

- For test preparation, choose the solution, check supported country/region, methods, features, Android hardware/software, and obtain a test account enabled by Adyen Support. The checklist calls for a test card and, only for the card-reader path, a test NYC1; it also calls for a supported Android mobile device, a POS app integrated with Terminal API, building the selected route and testing it. `warmUp` is recommended for an SDK integration, not stated as a universal Payments-app step.
- Going live separately calls for a live account if needed, a Mobile-solutions contract addendum and pricing with an Adyen contact, Support configuration of the live account, and card-reader rollout/quantity forecasting where relevant. Staff training and **live penny tests** are checklist steps. Their presence does not prove the contract was signed, a test ran, or funds were authorized, captured, settled or reconciled.
- The checklist says each **Mobile SDK version expires after six months** and Android minimum-version requirements may change. It calls for software distribution/update processes, system-message subscriptions, release-note monitoring, per-device diagnosis for installed SDK expiry, and reader firmware alerts for the card-reader path. It also calls for upgradeable compliant mobile hardware/software. The exact supported versions and regions live in linked requirement pages and must be checked separately.
- **SDK in your POS app:** the live branch calls for a dedicated live credential with only **Allow SDK download for POS developers**, a live SDK package, a separate live API-key/client-key credential with **Checkout webservice**, and live API key/endpoint for communication-session establishment. Google Play upload is optional; registration of the app with Adyen is listed. This branch applies to Tap to Pay or card-reader SDK solutions, not the separate Payments-app App Link flow.
- **Adyen Payments app:** its live branch also lists a live credential with only **Allow SDK download for POS developers**, then the Adyen app from Google Play, live **App Link URLs** and a live **Management API base URL**. Do not substitute the SDK branch's session setup or app registration for this branch from this checklist alone; check the linked build guide and current credentials before implementation.
- **Optional NYC1 dock:** order the dock plus Adyen's region-specific 12V/1.5A PD adapter, verify the required SDK and reader-firmware versions, show dock/Bluetooth/USB connection state in built-in or custom POS UI, and monitor/update dock firmware. The dock can charge the reader and, when USB-C connected, the mobile device; it can optionally replace Bluetooth with USB. The checklist does not establish present dock compatibility or successful reader operation.

### Detail locators · 2026-09-15

- Solution/region-feature choice, test enablement, supported device, Terminal API POS app, SDK-only warm-up and testing: [[raw/adyen/docs/point-of-sale/mobile-android/checklists/2026-09-15#Get-started checklist|Get-started checklist]] (raw lines 23–51). Linked support/requirements pages are navigation for exact eligibility.
- Live account, contract/pricing, Support configuration, SDK/OS/firmware maintenance, reader forecast, staff training and penny tests: [[raw/adyen/docs/point-of-sale/mobile-android/checklists/2026-09-15#Go-live checklist|Go-live checklist]] (raw lines 53–101).
- Two live credential/code branches: raw lines 75–97 under **Tab: SDK added to your POS app** and **Tab: Android Payments app**; the source does not verify today's role, endpoint or account availability.
- Optional dock order, Adyen adapter, version requirements, UI state and firmware duties: [[raw/adyen/docs/point-of-sale/mobile-android/checklists/2026-09-15#Checklist to add a dock|Checklist to add a dock]] (raw lines 103–126).

### Related · 2026-09-15

- [[adyen-mobile-pos]] — primary merchant Android-device in-person solution hub.
- [[adyen-mobile-card-readers]] — NYC1 reader and optional dock context.
- [[adyen-terminal-api]] — in-person POS request/response route.
- [[adyen-android-terminals]] — separate apps installed on Adyen payment terminals.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/mobile-android/checklists/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/mobile-android/checklists/2026-09-15|Adyen Android Mobile get-started and go-live checklists, captured 2026-09-15]]
