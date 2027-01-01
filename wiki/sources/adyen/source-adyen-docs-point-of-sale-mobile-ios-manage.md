---
title: "Manage an Adyen iOS Mobile solution"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/mobile-ios/manage"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/mobile-ios/manage/2026-12-27.md"
  - "adyen/docs/point-of-sale/mobile-ios/manage/2026-09-15.md"
tags: [adyen, point-of-sale, mobile-pos, ios, sdk-lifecycle, tap-to-pay, card-readers]
---

## Overview

The 2026-12-27 guide covers deployment and maintenance for Tap to Pay on iPhone and Card reader on iOS. Both share SDK and device OS requirements. Apple terms apply only to Tap to Pay, while firmware duties depend on the reader and USB dock used (lines 19–74, 104–216).

## Key takeaways

Before submitting an app update containing live SDK 3.24.0 or later, verify that App Store Connect declares Crash Data for App Functionality as linked to the user. Retain other applicable answers. Incomplete disclosure risks rejection. The app privacy manifest needs no change (lines 21–44).

Six months after SDK release, expiry blocks reader PIN transactions. Tap to Pay and reader transactions without PIN remain possible. Removal at 18 months blocks all transactions using that version and removes it from GitHub. From SDK 3.23.0, the POS app can read PaymentService.sdkExpirationDate. An unsupported iOS version below the required minimum blocks both payment paths (lines 104–157).

See lines 76–102 for Tap to Pay accessibility and branding, 164–184 for OS reminders, 186–230 for firmware and notifications, and 232–302 for language selection, fallback and receipts. Tap to Share requires an active Tap to Pay session, iPhone 12 or later and iOS 27 or later, even without a payment (lines 304–321).

> [!warning] Contradiction
> Conflict identified by the wiki’s comparison of the documented language fallbacks arises when the SDK reaches an unsupported app language and supports the OS language. The 2026-09-15 instructions direct readers to English despite listing the OS last in the card-reader hierarchy (lines 233–239, 250–258). The 2026-12-27 instructions specify the OS language first and English (US) only if neither language is supported (lines 273–279, 290–298). This difference in guidance establishes neither observed device behavior nor a rollout date. The supported list expands from 16 to 30 entries (2026-09-15 lines 212–229, 2026-12-27 lines 238–269). The reader-only priority order remains shopper-selected secondary language, tagged card language, configured primary language, app language and OS language. Shopper and merchant receipts still default separately to English, with changes through Support (2026-09-15 lines 241–262, 2026-12-27 lines 281–302).
>
> The 2026-09-15 guide began setup with Apple terms and listed Customer Area and release notes for SDK expiry lookup (lines 19–37, 115–121). The 2026-12-27 guide adds App Store Connect crash-data checks before submitting updates containing live SDK 3.24.0 or later and an in-app expiry lookup for the installed SDK from 3.23.0 (lines 21–44, 140–147).
>
> The earlier wiki summary of the 2026-09-15 guide overstated the policy by saying earlier MINOR or PATCH versions do not receive bug fixes. Both captures say Adyen does not support fixes for those versions and recommends upgrading if bugs arise (2026-09-15 line 113, 2026-12-27 line 138). SDK expiry and removal effects remain unchanged (2026-09-15 lines 85–103, 2026-12-27 lines 110–128). Both captures discuss deprecated iOS versions in Tap to Pay reminders without deprecating a payment operation (2026-09-15 lines 138–158, 2026-12-27 lines 164–184). Both describe a possible local accessibility obligation without naming a regulator (2026-09-15 lines 51–62, 2026-12-27 lines 76–87).

## Related

- [[adyen]] · [[adyen-mobile-pos]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's iOS Mobile management guide, captured 2026-09-15, covers tasks for going live and maintaining a merchant-device [[adyen-mobile-pos]] solution: accepting Apple's Tap to Pay terms, keeping the iOS Mobile SDK and device OS supported, updating reader and dock firmware where used, and monitoring version changes. These are ongoing operating conditions for Tap to Pay on iPhone and/or Card reader on iOS, not evidence that a particular merchant, device or transaction is currently eligible or successful.

### Key takeaways · 2026-09-15

- **Apple terms are Tap to Pay on iPhone only.** The terms must be accepted before Tap to Pay transactions. In test, acceptance occurs on the iPhone. In live Adyen for Platforms integrations, users are prompted on the iPhone at their first live Tap to Pay transaction on that phone. A live merchant that is neither a platform nor marketplace can accept through its merchant account in live Customer Area, covering iPhones transacting under that account; the page sends doubtful acceptance outcomes to Apple Business Connect because Adyen does not know every result. This terms procedure does not apply to Card reader on iOS.
- **SDK support has two different cutoff effects for both paths.** The page says an iOS Mobile SDK version expires six months after release: card-reader PIN transactions are blocked, while Tap to Pay on iPhone and card-reader transactions without PIN remain possible. Twelve months after expiry (18 months after release), removal blocks all transactions and removes that version from GitHub. Update to a supported SDK before removal; the page says earlier MINOR or PATCH versions do not receive bug fixes. Only SDK 2.9.0 or later is visible in Customer Area.
- **Device OS is another gate for both paths.** Below the minimum required iOS version, all Mobile SDK transactions are blocked. The page also gives a Tap to Pay on iPhone one-year OS-update rule and version-specific reminders/errors; the current minimum belongs to its separate software-requirements source, not this guide.
- **Reader hardware needs its own updates.** For Card reader on iOS, check and update reader firmware. A USB dock paired with that path has a separate firmware duty. The SDK supplies alert/update screens; custom UI must implement that functionality if the built-in UI is not used. These duties do not apply to Tap to Pay on iPhone alone.

### Detail locators · 2026-09-15

- Raw `## Accept Apple Terms of Use for Tap to Pay on iPhone` (lines 21–49): test versus live platform and merchant-account acceptance routes, Customer Area procedure and Apple Business Connect status caveat.
- Raw `## Enable accessibility mode for PIN transactions` and `## Set the transaction screen text` (lines 51–77): Tap to Pay-only accessibility toggle and transaction branding controls; location may make accessibility a regulatory requirement.
- Raw `## Keep the Mobile SDK up to date` (lines 79–121): expiry, removal, semantic-version support policy, Customer Area visibility and release-note lookup.
- Raw `## Keep the device OS up to date` (lines 123–158): minimum OS block and Tap to Pay reminder behavior by iOS release.
- Raw `## Keep the card reader up to date`, `## Keep the dock up to date`, and `## Stay informed about version changes` (lines 160–204): hardware-specific firmware checks, built-in versus custom update UI, system-message subscription.
- Raw `## Change the language` (lines 206–262): supported languages, English fallback, card-reader-only primary/secondary/card language priority, and Support-mediated receipt language.
- Raw `## Use Tap to Share` (lines 264–281): a separate Tap to Pay on iPhone session feature for device connection even without payment; the dated page lists iPhone 12+ and iOS 27+ and points to Apple's integration guide. This is not a payment outcome or a general Mobile SDK eligibility rule.

### Related · 2026-09-15

- [[adyen-mobile-pos]] — merchant mobile-device solution hub.
- [[source-adyen-docs-point-of-sale-mobile-ios]] — iOS solution overview and payment-interface distinction.
- [[adyen-mobile-card-readers]] — reader hardware boundary.
- [[adyen-ios-sdk]] — separately versioned native online-checkout SDK, outside this POS guide.
- [[adyen]] — provider context.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/mobile-ios/manage/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/mobile-ios/manage/2026-09-15|Manage your iOS Mobile solution, fetched 2026-09-15]]
