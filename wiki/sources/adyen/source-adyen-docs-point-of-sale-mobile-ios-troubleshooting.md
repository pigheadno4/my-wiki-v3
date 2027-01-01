---
title: "Adyen iOS Mobile POS error handling"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/mobile-ios/troubleshooting"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/point-of-sale/mobile-ios/troubleshooting/2026-12-27.md"
  - "adyen/docs/point-of-sale/mobile-ios/troubleshooting/2026-09-15.md"
tags: [adyen, point-of-sale, mobile-pos, ios, troubleshooting, pos-mobile-sdk]
---

## Overview

Adyen’s 2026-12-27 guide covers device security messages and Swift AdyenPOSError handling for the iOS Mobile SDK, including Tap to Pay on iPhone and NYC1 card readers. Users must resolve security issues before reusing the device. Developers handle SDK errors in their app and can retrieve localized messages with String(describing: error) (lines 19–25, 43–49).

## Key takeaways

For SYSTEM_CHANGE, the internet indicator conflicts with the network instruction. Restore a changed date or time and go online after a restart (line 40). PASSCODE_NOT_ENABLED cancels the transaction and blocks further offline transactions until resolved. Set a passcode. The required action says all previous Store and Forward transactions under the original passcode are irrecoverable, although the description and passcodeDisabled case say data may be lost (lines 35, 69).

Check malformed Terminal API requests and wait for an active transaction to finish before starting another (lines 51–58). Call warmUp() only in the foreground. For warmupInProgress in SDK 3.24.0 or later, wait for warm-up to finish before retrying resetSession(). The success screen timeout is 0.5–4 seconds, default 4 (lines 88–91). Back off excessive session requests (lines 93–99). Reader, Tap to Pay, education and firmware remedies appear at lines 60–80 and 101–124.

> [!warning] Contradiction
> Conflict within both captures persists for SYSTEM_CHANGE. The wiki’s 2026-10-14 summary of the 2026-09-15 guide grouped a date/time change and a restart under the instruction to connect. That overstated what connecting alone resolves. Both 2026-09-15 line 40 and 2026-12-27 line 40 show a crossed-out internet indicator yet direct the user to connect for security checks, explicitly require reversing a date/time change and require going online after a restart. The earlier wiki also grouped local-time tampering with network checks. Both captures mark internet as needed but specifically instruct the user to enable automatic date and time (line 31 in each).
>
> The 2026-09-15 lifecycle table covered foreground warm-up and success screen timing without a warmupInProgress row (lines 82–90). The 2026-12-27 table adds the instruction for SDK 3.24.0 or later to wait for warm-up to finish before retrying resetSession() when that error occurs (lines 82–91). The timeout range and default remain unchanged (2026-09-15 line 90, 2026-12-27 line 91). The device-message heading now specifies the iOS SDK (line 23 in each capture). This does not establish a new eligibility rule or an effective date.

## Related

- [[adyen]] · [[adyen-mobile-pos]] · [[adyen-mobile-card-readers]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's iOS Mobile POS error-handling guide, captured 2026-09-15, maps on-device security-attestation messages and public Swift `AdyenPOSError` cases to specific remedies. The enum can be thrown by payment, warm-up, diagnosis or firmware-update SDK calls and applies to both Tap to Pay on iPhone and paired NYC1 card-reader integrations. It is a dated troubleshooting reference for the in-person **iOS Mobile SDK**, separate from the native online-checkout [[adyen-ios-sdk]] and from Android Payments app/App Link flows. It does not establish current device eligibility, merchant entitlement, an actual payment outcome, or whether a failed operation is safe to replay. See [[adyen]], [[adyen-mobile-pos]], and [[adyen-mobile-card-readers]].

### Key takeaways · 2026-09-15

- A device security message must be resolved before the device is used again. The table distinguishes errors needing a network/security check (`NO_TOKEN`, `OFFLINE_DATA_TAMPERING`, expired offline token, local-time issue) from debugger, recording, screen-capture or overlay conditions to remove locally. `NON_SELF_RESOLVABLE` directs the user to Adyen Support. Its `SYSTEM_CHANGE` row has a crossed-out **Internet needed** indicator but instructs the user to connect to a network after a restart or date/time change; follow the stated action and verify current behavior instead of treating that indicator as definitive.
- `PASSCODE_NOT_ENABLED` says removal of the iOS device passcode cancels the transaction and **all earlier offline Store and Forward transactions performed with the original passcode are lost and cannot be recovered**. The SDK enum's `passcodeDisabled` wording is weaker: saved offline data **may** be lost. Restore a device passcode to resolve the security condition, but do not describe restoration as recovery of those transactions or as a payment result.
- For `AdyenPOSError`, `print(error)` or `error.localizedDescription` may only show an unreadable value such as `AdyenPOSError 6`; `String(describing: error)` yields the localized table message. The table's English text is reference text; actual language can follow card, configured primary/secondary, or device-language precedence.
- Transaction-stage cases are distinct: `malformedTransactionRequest` calls for checking Terminal API request structure; `transactionInProgress` says to wait for the current transaction to finish before starting another. `tooManyRequests` concerns **session-related** request rate and calls for waiting, backoff and review of session establishment. These remedies do not confirm the current transaction's financial status or authorize blind payment retries.
- Reader-only cases cover connection, pairing, battery information and invalid NYC1 firmware; firmware reasons distinguish no reader, no dock, missing delegate, no update available and update/retrieval failures. Tap-to-Pay-only cases distinguish unsupported device/iOS from an app that is not allowed, most likely because the Apple entitlement is missing. SDK lifecycle cases require foreground `warmUp()`, network/passcode checks for installation ID, and a `successScreenTimeout` from 0.5 to 4 seconds. See exact codes and actions in the raw tables before applying a remedy.

### Detail locators · 2026-09-15

- Security-attestation context, on-device codes, internet indicator and offline-data loss: [[raw/adyen/docs/point-of-sale/mobile-ios/troubleshooting/2026-09-15#Device error messages|Device error messages]] (raw lines 19–41).
- Public Swift enum scope, localized-message behavior and transaction cases: [[raw/adyen/docs/point-of-sale/mobile-ios/troubleshooting/2026-09-15#AdyenPOSError cases|AdyenPOSError cases]] and [[raw/adyen/docs/point-of-sale/mobile-ios/troubleshooting/2026-09-15#Transaction errors|Transaction errors]] (raw lines 43–58).
- NYC1 connection and passcode state, Tap to Pay model/entitlement, SDK lifecycle, and session rate limit: raw lines 60–98 under the corresponding headings. `tapToPayPaymentInterfaceFailure` directs retry and then Support if persistent, without proving payment state.
- Tap-to-Pay education cases and card-reader/dock firmware reasons: raw lines 100–123. Firmware-update retry guidance is about firmware operations, not replaying a payment.

### Related · 2026-09-15

- [[adyen-mobile-pos]] — primary merchant-device in-person solution hub.
- [[adyen-mobile-card-readers]] — NYC1 reader and dock hardware route.
- [[adyen-terminal-api]] — payment request/response context, separate from this error table.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/mobile-ios/troubleshooting/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/mobile-ios/troubleshooting/2026-09-15|Adyen iOS Mobile POS error handling, captured 2026-09-15]]
