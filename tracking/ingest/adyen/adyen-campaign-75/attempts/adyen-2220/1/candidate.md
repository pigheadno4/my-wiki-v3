---
title: "Adyen POS release notes: terminal software and mobile solutions"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/firmware-release-notes"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/firmware-release-notes/2026-12-27.md"
  - "adyen/docs/point-of-sale/firmware-release-notes/2026-09-15.md"
tags: [adyen, point-of-sale, release-notes, terminal-software, mobile-pos]
---

## Overview

Adyen’s 2026-12-27 release notes cover physical Android and Verifone Engage terminals, mobile Android and iOS SDKs for Tap to Pay and card readers, and the Android Payments app. Match the product, model and patch to its dated entry. SDK expiry, SDK removal and app support expiry have separate meanings (lines 20–35, 43–45, 72–74, 93–95).

## Key takeaways

For manual updates, the introduction lists Android 1.133, 1.130 and 1.126. Their patch maintenance dates are respectively the end of February 2027, September 2026 and 15 June 2026. Engage 1.120 is the final major release, with patches until 2030 and no downgrade from 1.120.17 to earlier patches (lines 27–31, 486–488, 708–710, 1021–1023, 1458–1462).

Adyen withdrew iOS SDK 3.20.0 and directs integrators to 3.21.0. Avoid 3.23.0 if supporting iOS below 18.0. Version 3.24.0 fixes that launch crash and requires live SDK users to update App Store Connect crash-data disclosures before their next submission (lines 43–65, 148–157, 352–371, 379–405).

Android SDK 2.21.0 and 2.22.0 can report an approved payment as canceled after focus loss. Check status before retrying. Version 2.23.2 fixes this and a restored-data security failure. The storage-clearing workaround deletes unuploaded offline payments and requires reboarding (lines 125–144, 248–249, 316).

> [!warning] Contradiction
> Conflict in the wiki’s reading of the manual-update list and dated maintenance windows. The 2026-09-15 wiki summary overstated Android 1.130 maintenance as running through September. Both captures say until September 2026 without specifying a day (2026-09-15 lines 31, 293–295 and 2026-12-27 lines 31, 708–710). Both still list 1.126 despite its 15 June 2026 maintenance cutoff and give 1.133 until the end of February 2027 (2026-09-15 lines 139–141, 594–596 and 2026-12-27 lines 486–488, 1021–1023). The September wiki also implied separate removal dates for the older SDK transaction-blocking notices. Those entries specify affected functions and support cutoffs only (2026-09-15 lines 801–803, 852–856, 914–916 and 2026-12-27 lines 1232–1234, 1287–1291, 1353–1355).
>
> The 2026-09-15 iOS SDK 3.20.0 entry already deprecated suppressFirmwareUpdateIndicator in favor of separate reader and dock controls. The 2026-12-27 entry retains that advice but adds withdrawal for slow transactions and directs existing integrators to 3.21.0 (September lines 43–64 and December lines 352–371, 379–405). September’s terminal 1.134 entry offered manual cellular operator selection on specified models through Support. December omits that item, which does not establish withdrawal (September lines 65–75 and December lines 407–420). Both describe an optional contactless store-and-forward restriction enabled through the account manager or Support. December clarifies that shoppers attempting contactless payment offline must insert their chip card when the restriction is enabled (September line 1033 and December line 1472).

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2026-09-15 snapshot of chronological release notes covers physical **Terminal software** (Verifone Engage and Android terminals), **Android SDK on mobile**, **iOS SDK on mobile**, and the **Android Payments app**. It records dated versions, patches, new and changed behavior, fixes, breaking changes, deprecations, expiry/removal or support dates, and known issues. Use the dated release entry and applicable product/model rather than a version number alone. See [[adyen]], [[adyen-terminal-management]], [[adyen-payment-terminals]], and [[adyen-mobile-pos]].

### Key takeaways · 2026-09-15

- For manually updated physical terminals, the introduction lists Android LTS v1.133, v1.130, or v1.126 and Verifone Engage v1.120. The dated entries qualify that list: 1.126 says patch maintenance ended 15 June 2026, before this capture; 1.130 says through September 2026; 1.133 says through February 2027. Check the version entry and separate update strategy when selecting a maintained LTS release. The page calls 1.120 the final **major** Engage update due to the PCI PTS 6 transition, while its entry says patch maintenance continues until 2030; Engage 1.120.17 cannot be downgraded to an earlier patch. This snapshot is not evidence of a device's installed version or eligibility. See raw lines 20–35, 139–145, 293–295, 594–596, 1019–1023 and 1133–1179.
- Availability and issue status are patch/model-specific. For example, terminal 1.127 is unavailable for S1U2 and records an Adyen-app unassignment issue (lines 558–572); 1.126.3–1.126.5 are unavailable for S1U2 and record the same issue, with a 1.126.6 fix (lines 594–665). The 1.120 entry similarly records S1U2 patch exclusions and later Android/Engage patch fixes (lines 1019–1179). Do not read a later fix as applying to every earlier patch.
- The mobile categories have separate lifecycles and implementation changes. iOS and Android SDK entries state version-specific expiry/removal dates, while Android Payments app entries state support expiry. Some older SDK entries specify a transaction-blocking support cutoff distinct from SDK removal: iOS SDK 3.11.1 blocks NYC1 PIN transactions after 12 April 2026, iOS SDK 3.12.0 after 25 April 2026, and Android SDK 2.8.0 blocks Tap to Pay on Android and NYC1 PIN transactions after 15 March 2026 (raw lines 801–807, 852–856, 914–916). These effects are tied to those releases and functions. Migration gates also include Android SDK 2.14.0's dataSync foreground-service Play declaration (lines 513–525), iOS SDK 3.18.0's iOS 18.4 minimum to use all SDK functionality and separate device-passcode requirement to call any PaymentService function (lines 203–212), and Android Payments app 1.0.0's App Links replacement for deprecated deep links (lines 784–799). Consult the entry for the version actually integrated.
- The release notes include outcome-sensitive defects and fixes. Terminal 1.126.8 fixes a case where capture occurred but the successful payment response was missing (lines 594–608). Android SDK 2.18.0 and iOS SDK 3.16.0 introduce beta recent-transaction outcome queries with Adyen account-manager contact (lines 193–201 and 352–365). These entries do not confirm a particular payment's outcome; use the appropriate transaction-status workflow.
- Historical known issues must remain tied to the affected release. Examples include pre-1.103 Store-and-Forward transactions failing after later updates and being discarded after two months in 2024 entries, with later fixes recorded (lines 2224–2253 and 2328–2330), and the 2020 UX/Engage security-patch split (lines 4648–4657 and 4763–4765).

### Detail locators · 2026-09-15

- **Current snapshot entry heads and support clocks:** lines 43–260 (September–June 2026); 269–694 (June–January 2026).
- **Engage final-major/LTS patch sequence:** lines 1019–1179; **Android LTS/model caveats:** lines 139–145, 293–350, 594–669.
- **Mobile SDK/API migration, support cutoffs, and reader firmware history:** lines 160–229, 513–555, 784–918, 1719–1794, 2628–2691, 2726–2765.
- **Older terminal software changes, exceptions, and known issues:** lines 1805–2253, 2272–2607, 2693–2815, 2950–3120, 3121–4765.
- **Release-update strategy and device state:** follow [[source-adyen-docs-point-of-sale-release-updating]] and [[source-adyen-docs-point-of-sale-release-updating-manual-deployment]] separately. The page metadata's 2025-11-27 `last_modified` predates its 2026 entries (raw lines 1–14, 43–65); treat the dated release entries as snapshot content, not that metadata field as a reliable latest-entry cutoff.

### Related · 2026-09-15

- [[adyen-terminal-management]]
- [[adyen-payment-terminals]]
- [[adyen-mobile-pos]]
- [[source-adyen-docs-point-of-sale-release-updating]]

## Raw Sources

- [[raw/adyen/docs/point-of-sale/firmware-release-notes/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/firmware-release-notes/2026-09-15|Adyen POS release notes, 2026-09-15 capture]]
