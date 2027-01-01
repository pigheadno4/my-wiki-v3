---
title: "Manage your Android Mobile solution | Adyen Docs"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/mobile-android/manage"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/mobile-android/manage/2026-12-27.md"
  - "adyen/docs/point-of-sale/mobile-android/manage/2026-09-15.md"
tags: [adyen, point-of-sale, mobile-pos, android, mobile-sdk, lifecycle]
---

## Overview

The 2026-12-27 guide covers live registration, software maintenance and language selection for Android Mobile in-person payments (lines 21–33, 67–77, 123–184, 263–334).

## Key takeaways

For merchant-built Android Tap to Pay and Card reader Mobile SDK apps, Google Play distribution is optional. Play submissions require Data safety information and, from SDK 2.14.0, declaration of foreground service types used. Incomplete synchronization can leave accepted transactions unsettled (lines 23–65).

Regardless of distribution, register the package name and signing-certificate SHA-256 fingerprint in the live Customer Area. Adyen blocks live transactions from unregistered apps or registered apps it detects have been tampered with. Deleting a fingerprint unregisters the linked app and blocks transactions within ten minutes. These instructions exclude the Android Payments app (lines 23–31, 67–121).

Mobile SDK expiry six months after release blocks Tap to Pay and reader PIN transactions. Reader transactions without PIN remain possible until SDK removal twelve months later blocks all transactions and removes the version from GitHub (lines 123–152).

The separate Payments app section excludes Android Tap to Pay and Card reader integrations. App expiry six months after release disables Tap to Pay. The section also mentions reader transactions without PIN despite excluding Card reader, so it establishes no reader fallback for the expired app (lines 172–186).

See lines 200–247 for minimum-OS blocking and reader and dock firmware duties, 249–261 for notifications and 263–334 for language selection and receipt changes.

> [!warning] Contradiction
> Conflict. The 2026-09-15 guide listed OS language last in the transaction hierarchy but explicitly directed the SDK to English when the app language was unsupported (lines 284–290, 299–307). The 2026-12-27 guide retains the hierarchy and explicitly tries the OS language after an unsupported app language, using English if neither is supported (lines 305–311, 322–330). It adds regional matching and expands the supported-language list from 12 to 31 entries, specifying Brazilian and European Portuguese where the earlier list said Portuguese (2026-09-15 lines 267–282, 2026-12-27 lines 269–303, 313). These changes establish neither a rollout date nor withdrawal of Portuguese support. Receipt language changes still require Support (2026-09-15 lines 309–311, 2026-12-27 lines 332–334).
>
> The 2026-10-14 wiki overstated what an expired Android Payments app can do by implying that it offers a reader fallback. Both captures scope the app maintenance section to the Payments app and exclude the separate Android Tap to Pay and Card reader integrations. Both say the app loses Tap to Pay six months after release at version expiry, yet also say only reader transactions without PIN remain possible. Given the section's Card reader exclusion, the wiki cannot infer reader support for the expired app from that sentence (2026-09-15 lines 170–184, 2026-12-27 lines 172–186).
>
> The separate Mobile SDK maintenance section expressly covers Android Tap to Pay and Card reader and excludes the Payments app. Both captures allow reader transactions without PIN after SDK expiry at six months, while blocking Tap to Pay and reader PIN transactions. Twelve months after expiry, removal blocks all transactions on that SDK version and removes it from GitHub. Neither capture gives a Payments app removal deadline (2026-09-15 lines 121–150, 170–196, 2026-12-27 lines 123–152, 172–198).
>
> The 2026-10-14 wiki misleadingly suggested that registration substitutes for Google Play distribution. Both captures require live registration of merchant-built Android Tap to Pay and Card reader Mobile SDK apps regardless of optional Google Play distribution. Both exclude the Android Payments app from those instructions and retain the Play declaration requirements and synchronization warning (2026-09-15 lines 21–63, 65–91, 2026-12-27 lines 23–65, 67–93).
>
> The 2026-10-14 wiki also grouped SDK version dates too broadly. Both captures document Customer Area lookup for SDK expiry, with visibility from version 1.0.0, and direct readers to release notes for SDK expiry and removal dates (2026-09-15 lines 133, 162–168, 2026-12-27 lines 135, 164–170).
>
> The 2026-10-14 wiki further overstated release-note coverage by grouping release notes with system messages for all four categories of version changes. Both captures tell users of all Android Mobile solutions to subscribe to Customer Area system messages for SDK, reader, Payments app and minimum-OS changes. Under Mobile SDK releases and Mandatory updates, users select email, Notification center or both. The notification section directs readers to release notes for specific SDK and Payments app expiry dates. Separate SDK guidance covers removal dates. Neither capture establishes release notes as the channel for every listed change (2026-09-15 lines 133, 247–259, 2026-12-27 lines 135, 249–261).
>
> Minimum-OS blocking and reader and dock firmware duties remain unchanged (2026-09-15 lines 198–245, 2026-12-27 lines 200–247).

## Related

- [[adyen]] · [[adyen-mobile-pos]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide covers distribution and ongoing software maintenance for Android Mobile in-person payment solutions. Its instructions distinguish Android Tap to Pay and Card reader integrations using a merchant-built Mobile SDK app from the Android Payments app, and specify which tasks apply to all Android Mobile solutions. The pinned page was fetched 2026-09-15 and records a 2026-03-17 last-modified timestamp; exact current versions and eligibility need current product/account checks. [[adyen]] [[adyen-mobile-pos]]

### Key takeaways · 2026-09-15

- For Android Tap to Pay and Card reader, Google Play distribution of the Mobile SDK-enabled app is optional. A merchant-built app going live must instead be registered in the **live** Customer Area with its package name and signing-certificate SHA-256 fingerprint. The guide says Adyen blocks all live transactions from an unregistered or tampered registered app. Multiple signing certificates for versions of the same app can be registered. Deleting a fingerprint unregisters the linked app, can take up to ten minutes to take effect, and blocks transactions with that app. These registration instructions expressly do **not** apply to the Android Payments app. See **Upload your app to Google Play** and **Register your app with Adyen**, pinned raw lines 21–39 and 65–119.
- For Tap to Pay and Card reader Mobile SDK integrations, the guide says each SDK version expires six months after release and is removed twelve months after expiry (eighteen months after release). At expiry, Android Tap to Pay and card-reader PIN transactions are blocked, while card-reader transactions without PIN remain possible. At removal, all transactions are blocked and the version is removed from GitHub. Version-specific dates are routed to Customer Area and release notes; the page does not specify a currently supported SDK version. See **Keep the Mobile SDK up to date**, pinned raw lines 121–168.
- The **Android Payments app** has its own six-month version expiry rule. The page says an expired app version no longer permits Tap to Pay on Android transactions, while only card-reader transactions without PIN remain possible. It does not state a Payments-app removal deadline. Its app-version maintenance section expressly excludes the merchant-built Tap to Pay and Card reader integrations. See **Keep the Android Payments app up to date**, pinned raw lines 170–196.
- Device OS maintenance applies to **all Android Mobile solutions**. The guide says Mobile SDK transactions are blocked below the minimum required Android version and sends readers to the software-requirements page for that minimum. Card-reader firmware maintenance applies only to the Android Card reader solution; dock firmware maintenance applies only to a card reader with a dock. Both require regular update checks, and a custom UI must supply update alerts/start controls if the SDK's built-in screens are not used. See pinned raw lines 198–245.
- The page points to Customer Area system messages and release notes for SDK, reader, Payments app and minimum-OS changes. It also describes SDK-supported UI languages, fallback and selection hierarchy, and says receipt-language changes require Support. These are dated documentation instructions, not proof of account notification setup or live device state. See pinned raw lines 247–311.

### Detail locators · 2026-09-15

- **Upload your app to Google Play** (pinned raw lines 21–63) — applicability, optional distribution, SDK Data safety fields, and version-2.14.0-or-later foreground-service declaration text and transaction-sync rationale.
- **Register your app with Adyen** (pinned raw lines 65–119) — scope, certificate/package data, live Customer Area path, blocked live transactions, multiple certificates, and destructive unregister behavior.
- **Keep the Mobile SDK up to date** (pinned raw lines 121–168) — exact expiry/removal effects, semantic versioning, support policy, and version-specific expiry lookup.
- **Keep the Android Payments app up to date** (pinned raw lines 170–196) — distinct app scope, six-month expiry and resulting transaction limits, plus support policy.
- **Keep the device OS up to date; Keep the card reader up to date; Keep the dock up to date** (pinned raw lines 198–245) — applicability, minimum-OS block, firmware maintenance, and built-in versus custom update UI.
- **Stay informed about version changes; Change the language** (pinned raw lines 247–311) — notification path, dated language list, UI fallback/hierarchy, and receipt-language Support route.

### Related · 2026-09-15

- [[adyen-mobile-pos]] — shared merchant-mobile in-person payments route.
- [[adyen-mobile-card-readers]] — physical card-reader and dock context.
- [[adyen-android-terminals]] — Adyen payment-terminal app deployment, distinct from merchant mobile app registration.
- [[adyen-android-sdk]] — native online-checkout SDK, separate from this in-person Mobile SDK lifecycle.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/mobile-android/manage/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/mobile-android/manage/2026-09-15|Adyen Android Mobile management guide, fetched 2026-09-15]]
