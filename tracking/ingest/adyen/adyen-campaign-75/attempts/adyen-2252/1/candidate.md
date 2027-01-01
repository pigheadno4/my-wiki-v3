---
title: "Adyen Android Mobile solution error handling"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/mobile-android/troubleshooting"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/mobile-android/troubleshooting/2026-12-27.md"
  - "adyen/docs/point-of-sale/mobile-android/troubleshooting/2026-09-15.md"
tags: [adyen, point-of-sale, mobile-pos, android, troubleshooting, security]
---

## Overview

The 2026-12-27 guide distinguishes Android Mobile SDK device attestation errors and payment security responses from Android Payments app errors shown in the UI or App Link. Users must resolve attestation issues before reusing the device. Payments app errors usually require a code fix (lines 19–29, 47–64).

## Key takeaways

Match the device code to its action. ANDROID_NOT_UPDATED and SECURITY_PATCH_LEVEL_OUTDATED call for an SDK update, INVALID_NYC1_FIRMWARE_VERSION for a reader update. DEVELOPER_OPTIONS_ON occurs only for PIN transactions in Test. For SYSTEM_CHANGE, the internet column shows a cross despite instructions to connect and to restore changed date or time (lines 33–45).

When the SDK stops an insecure payment, check Response.ErrorCondition. DeviceNotSafe covers rejection at the start and, from SDK 2.23.2, during payment. SecurityBlock covers cancellation on the PIN screen. Log the free-text AdditionalResponse message without parsing it and follow the SDK’s on-screen advice (lines 49–60).

For deferred reboarding, check the App Link error even if boarded is true. Wait for any payment to finish. At the boarding step, restart the full flow with a fresh boardingToken (lines 75, 89). For overlapping payments, await or check the earlier result before deciding whether to retry (line 106).

> [!warning] Contradiction
> Conflict in the wiki’s reading of the error tables. The 2026-09-15 wiki summary treated an after-payment 05_ response as unable to establish success and grouped lines 86–89 as after-payment failures. The 2026-09-15 capture gave no outcome for the UI return-URL errors at line 59 and did not specify timing for the App Link decoding and encryption errors at lines 86–87. The 2026-12-27 guide still leaves those two errors unstaged (lines 107–108), but explicitly identifies UI 05_005 as approved and 05_006 as failed when no app can handle the return URL. Neither response was sent back (line 72). The earlier wiki’s instruction to inspect payment state before any new payment was a precaution, not an explicit rule in the September retry rows (lines 87–89). December gives a specific check and conditional retry for an overlapping payment link (line 106).
>
> The 2026-09-15 table paired 01_105 with 01_005, placed 03_020 during boarding, described 05_007 and 05_008 both before and after payment, and described 03_021 using 03_020 (lines 59, 84–85). The 2026-12-27 table uses 01_005 for the boarding status check, places 03_020 before payment and 05_007 and 05_008 after payment, and lists 05_008 under App Link (lines 72, 103, 109). It no longer lists 02_015, 03_021, 05_010 or 05_016 separately (September lines 69, 84–85, 89 and December lines 68–115). Omission does not establish retirement.
>
> December adds SDK payment security response handling, reboarding safeguards, transaction status and diagnosis errors, and distinctions among missing results and responses (lines 47–60, 73–76, 88–89, 104–115). Device remedies, the SYSTEM_CHANGE connectivity discrepancy and the current-device boarding request token requirement remain unchanged (2026-09-15 lines 31–47, 67 and 2026-12-27 lines 29–45, 84).

## Related

- [[adyen]] · [[adyen-mobile-pos]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's Android Mobile error-handling page, captured 2026-09-15, maps two distinct error surfaces: security-attestation/device errors for a merchant integration with the **Android Mobile SDK**, and UI/App Link errors for the separate **Android Payments app** route. It belongs to [[adyen-mobile-pos]], not apps installed on Adyen payment terminals or the [[adyen-android-sdk]] for online checkout. The page gives possible causes and corrective actions for listed codes, not a payment-outcome ledger or proof that a retry is safe.

### Key takeaways · 2026-09-15

- In the Android Mobile SDK route, Adyen performs regular mobile-device security checks. An attestation issue appears on the device and must be resolved before the device is used again. The device-error table distinguishes whether internet is marked as needed and identifies codes for developer/debug settings, local time change, security token and network checks, SDK update, offline store-and-forward limits, and `INVALID_NYC1_FIRMWARE_VERSION` for the **NYC1 card reader**. `NON_SELF_RESOLVABLE` directs the operator to Adyen Support. Preserve the table's exact code-to-action mapping; an Android device error is not automatically a card-reader error.
- The Android Payments app section is a separate UI/App Link table. Prefixes and descriptions identify onboarding check (`01_...`), boarding (`02_...`), before-payment (`03_...`) and after-payment (`05_...`) contexts for many codes. It covers return URL and encoding, boarding/request tokens, device-bound installation ID (`02_010`), Payments app role or encryption passphrase (`02_003`), Terminal API request encoding/shape/encryption, NFC availability (`03_018`), and response decoding/encryption or transaction-ID extraction after payment. `02_010` specifically requires a new boarding request token for the current device, rather than reuse of one issued to a different device.
- The page recommends restarting onboarding for particular boarding/token/security-credential errors, checking network or request configuration for others, and contacting Support where specified. Those actions are **code-specific**. An after-payment `05_...` response, App Link failure or generic error does not establish whether the financial transaction succeeded; inspect the actual payment state before initiating another payment. The raw's `Try again` wording for `05_004` and `05_009` does not by itself establish an idempotent payment retry.
- The snapshot has internal table inconsistencies that should not be silently corrected: the row labeled `01_105` describes `01_005`; the `SYSTEM_CHANGE` row marks internet as not needed but its action instructs a network connection; the row labeled `03_021` at raw line 85 names `03_020` in its description, while the `03_020` row at line 84 also describes boarding despite its `03_` prefix; and `05_007`/`05_008` descriptions refer to both before and after payment. Use exact code and observed stage when diagnosing.

### Detail locators · 2026-09-15

- Raw opening and `## Device error messages` (lines 19–47): Android Mobile SDK attestation identity, device/NYC1 codes, internet-needed column and actions. `ANDROID_NOT_UPDATED` and `SECURITY_PATCH_LEVEL_OUTDATED` say to update the **SDK** in this table; do not silently rewrite that as an OS-update instruction.
- Raw `## Error messages for the Android Payments app` (lines 49–89): Payments app UI/App Link identity and exact error-code table. Rows 55–59 cover return URLs and installation ID; 60–71 cover role/passphrase, boarding tokens, network and device mismatch; 72–85 cover Terminal API request and security-credential failures; 86–89 cover after-payment response/URL failures. The table's possible causes are not guaranteed diagnoses.
- Raw `## See also` (lines 91–93): navigation to Android Mobile solution maintenance; this link alone does not establish maintenance behavior.

### Related · 2026-09-15

- [[adyen-mobile-pos]] — merchant-device Mobile POS routes and sibling Android build guides.
- [[adyen-terminal-api]] — request and response model referenced by the Payments app error table.
- [[adyen-mobile-card-readers]] — NYC1 reader context, distinct from handset security errors.
- [[adyen-android-terminals]] — separate Adyen payment-terminal app path.
- [[adyen-android-sdk]] — separate native online-checkout SDK.
- [[adyen]] — provider context.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/mobile-android/troubleshooting/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/mobile-android/troubleshooting/2026-09-15|Android Mobile error handling, fetched 2026-09-15]]
