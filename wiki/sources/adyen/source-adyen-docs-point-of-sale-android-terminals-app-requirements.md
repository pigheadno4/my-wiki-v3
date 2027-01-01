---
title: "Adyen Android payment-terminal app requirements"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/android-terminals/app-requirements"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/android-terminals/app-requirements/2026-12-27.md"
  - "adyen/docs/point-of-sale/android-terminals/app-requirements/2026-09-15.md"
tags: [adyen, point-of-sale, android-terminals, app-requirements, apk, security]
---

## Overview

Adyen describes app requirements and testing for Android payment terminals in Terminal API or standalone solutions. P630 and M450 support app installation but lack certificate installation and app-detail viewing. Adyen discourages merchant apps on P630 because of limited storage (2026-12-27, lines 19–37).

## Key takeaways

APK limits are 200 MB live and 700 MB in test. Declare minSdkVersion in AndroidManifest.xml, support the terminal OS, match native libraries to its CPU and use a unique versionCode per Customer Area release. Check regional availability in the live Customer Area (2026-12-27, lines 43–80).

Adyen marks apps with unlisted permissions invalid at upload. For WebView on Verifone terminals, declare com.verifone.permission.EXTERNAL_WEBVIEW in AndroidManifest.xml or pages may fail to load. Check compatibility against the terminal software and Android version (lines 82–116 and 131–154).

Adyen prohibits CATEGORY_HOME launcher apps, the manifest testOnly flag, creating your own accessibility service and requesting android.permission.BIND_DEVICE_ADMIN. Terminals lack a browser, Google Play services and debug mode. Installed apps can be upgraded or uninstalled but cannot be downgraded (lines 118–129).

Debug with adb on a regular USB-debugging-capable Android device. Upload and install the app on a test terminal for local or cloud Terminal API integration tests, then repeat with a live Customer Area and live terminal (lines 156–166).

> [!warning] Contradiction
> Conflict in the wiki's application of the dated permission lists. The 2026-09-15 guide omitted EXTERNAL_WEBVIEW from its exclusive allowlist and said unlisted permissions invalidate an app at upload (lines 80–113 and 128–141). The 2026-12-27 guide retains that upload rule but lists EXTERNAL_WEBVIEW for Verifone terminals only. Developers using WebView there must declare com.verifone.permission.EXTERNAL_WEBVIEW in AndroidManifest.xml or web pages may fail to load (lines 82–116 and 146–154). Applying September's list to December would incorrectly classify that declaration as unlisted. Neither capture establishes when enforcement changed.
>
> September documented app installation support and unsupported certificate installation on P630 and M450. December explicitly adds that viewing app details is unsupported on both. Adyen continues to discourage merchant apps on P630 because of limited storage (2026-09-15, lines 34–35, 2026-12-27, lines 36–37). September's silence about viewing details does not establish prior support.
>
> The wiki's summary of the 2026-09-15 capture overstated the accessibility restriction by saying terminal apps cannot use a custom accessibility service. Both guides prohibit creating your own accessibility service. Neither establishes a general ban on using an existing service. The wiki also described a prohibition on using android.permission.BIND_DEVICE_ADMIN. Both guides specifically prohibit apps from requesting that permission (2026-09-15, lines 121 and 126, 2026-12-27, lines 124 and 129).
>
> The September wiki called the S1E4Pro and S1F4Pro Build.MODEL values similar. Both captures print the identical value S1F4 PRO for those two rows, so that value alone cannot distinguish them (2026-09-15, lines 62 and 65, 2026-12-27, lines 64 and 67). The wiki described Android 13 WebView at terminal software 1.108 or earlier as having no entry. Both tables explicitly mark it unavailable (2026-09-15, line 139, 2026-12-27, line 142).
>
> September already labeled FLASHLIGHT deprecated and covered by CAMERA, and USE_FINGERPRINT deprecated at API level 28 with USE_BIOMETRIC recommended. December repeats those permission descriptions without documenting a new operation deprecation (2026-09-15, lines 98 and 108, 2026-12-27, lines 101 and 111).

## Related

- [[adyen]] · [[adyen-android-terminals]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's Android-terminal app requirements page describes upload checks, device compatibility, allowed permissions, runtime restrictions, WebView versions, and a test path for apps installed on Adyen Android **payment terminals** in Terminal API or standalone solutions. It concerns apps on those devices, not a merchant-phone Mobile SDK or the separately versioned Android online-checkout SDK. The 2026-09-15 snapshot does not establish current regional model availability, app approval or successful deployment. [[adyen]] [[adyen-android-terminals]]

### Key takeaways · 2026-09-15

- The APK maximum is 200 MB in live and 700 MB in test. Its manifest must include `minSdkVersion`; the app must run on the terminal's Android version. The raw model/region/OS/API-level/`Build.MODEL`/CPU table is a dated compatibility snapshot, and Adyen calls the regional rollout work in progress. Check live Customer Area for regional terminal availability. Unique `versionCode` values are required for each Customer Area release, and native-code libraries must match the terminal's ARMv7 or ARM64 ABI. See `## App specifications`.
- The page advises against merchant apps on P630 due to limited storage. In this snapshot P630 and M450 support app installation, but certificate installation is unsupported. See `## Requirements`.
- Only the listed Android app permissions are allowed; an APK with an unlisted permission is marked invalid at upload. Terminal apps cannot use a `CATEGORY_HOME` launcher, manifest `testOnly`, a custom accessibility service, or `android.permission.BIND_DEVICE_ADMIN`. The terminals lack debug mode, an installed browser, and Google Play services. An installed app cannot be downgraded; the page allows upgrade or uninstall. See `## Allowed permissions` and `## Restrictions`.
- A WebView app must be compatible with the version for its terminal software and Android OS; the table differentiates Android 13, 10 and 9, including no Android 13 WebView entry at software 1.108 or earlier. Read the current device value at **Settings > Device info**; Support is the route for requesting a specific WebView version. See `## WebView versions`.
- USB ADB debugging cannot be enabled on Adyen payment terminals for security reasons. Adyen routes debugging to a regular Android device, then upload/install and Terminal API integration tests on a test terminal, then final integration testing with a live Customer Area and live terminal. Those steps are testing guidance, not evidence that an app or payment passed them. See `## Debug and test`.

### Detail locators · 2026-09-15

- `## App specifications`: exact per-model regional rows and Android/API-level/CPU/`Build.MODEL` values; the AMS1 `minSdkVersion` example and ABI names `armeabi-v7a`, `armeabi`, `arm64-v8a`. The table labels both S1E4Pro and S1F4Pro with similar `Build.MODEL` strings; keep those row identities as printed and verify device identity separately.
- `## Allowed permissions`: full allowlist, including location, camera, network, storage and biometric entries; listed permission availability is not proof of a particular terminal's hardware capability or granted runtime permission.
- `## WebView versions`: terminal-software-to-Android-WebView version matrix. This is distinct from a general browser, which the Restrictions section says is absent.
- `## Debug and test`: regular-device adb debug, test-terminal local/cloud Terminal API integration checks, support log route, and later live-terminal testing.

### Related · 2026-09-15

- [[adyen-android-terminals]] — Android payment terminal app and deployment routes.
- [[adyen-terminal-api]] — integration-message boundary for the described terminal tests.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/android-terminals/app-requirements/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/android-terminals/app-requirements/2026-09-15|Adyen Android app requirements, fetched 2026-09-15]]
