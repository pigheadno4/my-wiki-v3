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

The 2026-12-27 guide distinguishes Android Mobile SDK device and payment security errors from Android Payments app UI and App Link errors. Users must resolve attestation issues before reusing the device. Payments app errors usually require a code fix (lines 19–29, 47–64).

## Key takeaways

Update the SDK for ANDROID_NOT_UPDATED or SECURITY_PATCH_LEVEL_OUTDATED and the NYC1 reader for invalid firmware. DEVELOPER_OPTIONS_ON is PIN-only in Test. SYSTEM_CHANGE marks internet unnecessary despite instructions to connect and reverse any date or time change (lines 33–45).

In Response.ErrorCondition, DeviceNotSafe means the SDK security check rejected the device at payment start or, from SDK 2.23.2, during payment. SecurityBlock means cancellation on the PIN screen for device security. Log the AdditionalResponse message without parsing it and follow the SDK’s payment-screen advice (lines 49–60).

For Payments app App Link 01_010 or 02_023, an active payment or unknown payment status defers reboarding. Check error even when boarded is true. Wait for any payment to finish. At the status check, 01_010 preserves the session and issues no boarding request token. Retry reboarding. At boarding, 02_023 saves or clears nothing. Restart the full flow for a new boardingToken. Never reuse the previous token (lines 75, 89).

App Link 03_024 means a new payment link arrived while the earlier payment was still being handled, possibly awaiting result delivery. Wait for that result or request transaction status. Retry the rejected request only when no transaction is in progress and payment is still needed (line 106).

> [!warning] Contradiction
> Conflict in the wiki’s interpretation of payment outcomes and timing. The wiki summary of 2026-09-15 treated after-payment 05_ errors as unable to establish success and grouped lines 86–89 as after-payment failures. The 2026-09-15 capture gave no outcome for UI 05_005 or 05_006 and instructed users to fix the incorrect return URL (line 59). It did not explicitly place App Link 05_003 or 05_004 after payment (lines 86–87). The 2026-12-27 capture still leaves those two stages unspecified (lines 107–108). It now says that after payment, when the return URL is incorrect and no app can handle it, UI 05_005 means approved and 05_006 means failed. Neither response was sent back (line 72). Approval alone does not establish capture or settlement.
>
> The earlier wiki’s instruction to inspect payment state before initiating another payment was a precaution. The 2026-09-15 retry rows did not impose that general rule (lines 87–89). The 2026-12-27 guide specifically addresses overlapping payment links under App Link 03_024. Wait for the earlier result or request transaction status. Retry the rejected request only when no transaction is in progress and payment is still needed (line 106). Generic retry wording still does not establish that repeating a payment is safe (lines 108–115).
>
> The 2026-09-15 table paired 01_105 with 01_005, placed 03_020 during boarding, described 05_007 and 05_008 both before and after payment, and described 03_021 using 03_020 (lines 59, 84–85). The 2026-12-27 table uses 01_005 for the boarding status check, places 03_020 before payment and 05_007 and 05_008 after payment, and lists 05_008 in the App Link (lines 72, 103, 109). The newer table omits 02_015, 03_021, 05_010 and 05_016. Their absence does not establish retirement (2026-09-15 lines 69, 84–85, 89 and 2026-12-27 lines 68–115).
>
> Compared with the device and Payments app tables of 2026-09-15 (lines 25–89), the 2026-12-27 guide adds SDK payment security responses, boarding status and rollback cases, deferred reboarding safeguards, configuration signature failures, transaction status and diagnosis errors, and distinctions among missing results and responses (lines 47–60, 73–76, 88–89, 96, 104–115). Device remedies, the SYSTEM_CHANGE connectivity discrepancy and the requirement for a current-device boarding request token on 02_010 remain unchanged (2026-09-15 lines 31–47, 67 and 2026-12-27 lines 29–45, 84).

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
