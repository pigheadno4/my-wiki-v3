---
title: "Make a POS diagnosis request | Adyen Docs"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/diagnostics/request-diagnosis"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/diagnostics/request-diagnosis/2026-12-27.md"
  - "adyen/docs/point-of-sale/diagnostics/request-diagnosis/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-api, diagnosis, mobile-sdk, offline-payments]
---

## Overview

Adyen’s Terminal API diagnosis request checks payment terminal health or mobile device security and reports pending offline payments where supported. It covers payment terminals and Android or iOS Mobile SDK Tap to Pay or card reader integrations. It excludes the Mobile Payments app (2026-12-27, lines 19–40, 315–317).

## Key takeaways

The POS sends a Diagnosis request using protocol 3.0 and a 1–10 character alphanumeric ServiceID unique per POIID over the preceding 48 hours. POIID identifies the terminal by model and serial number or the SDK by installation ID (2026-12-27, lines 60–70, 329–339).

For terminals, start with HostDiagnosisFlag false. If unconfirmedBatchCount exceeds zero, send another diagnosis with true and inspect HostStatus[].IsReachableFlag. On UX300 or UX410, stop using the terminal immediately if tamperStatus is ARS_TRIGGERED (lines 76, 138–144, 215–223, 270–274).

For mobile, true prompts the SDK to attempt a security scan, supported offline forwarding and iOS-only capture retries. False prevents that connection. Base64URL-decode attestationStatus and, if present, storeAndForwardStatus. From Android SDK 2.23.2, show resolvableIssues[].message to the user and use resolvableIssues[].name only for logging because it can vary for the same problem (lines 315–323, 345, 376–387, 423, 442–454).

Diagnosis fails with Busy when the payment terminal or Mobile SDK is already processing another request. Diagnostic success alone establishes no payment outcome (lines 294–304, 380–387, 466–480).

> [!warning] Contradiction
> Conflict with the 2026-10-13 wiki summary at line 21 concerns the mobile response format. The summary incorrectly described storeAndForwardStatus and attestationStatus as decoded objects supplied in Response.AdditionalResponse. Both the 2026-09-15 guide (lines 374–383, 421, 440) and the 2026-12-27 guide (lines 376–385, 423, 442) describe Base64URL-encoded strings. The recipient decodes storeAndForwardStatus if present and decodes attestationStatus to obtain the security results as JSON.
>
> The 2026-09-15 guide described resolvableIssues[].name as a short problem description and message as a fuller explanation with possible remedies (lines 440–450). The 2026-12-27 guide adds instructions from Android SDK 2.23.2. Only issues with available advice appear in this list. Show the user message, which matches the payment screen’s advice in the device language or falls back to English if the SDK does not support that language. Use name only for logging because it can vary for the same problem (lines 442–454). The captures establish neither an equivalent iOS rule nor a rollout date.
>
> The 2026-10-13 wiki summary at line 22 understated the protocol requirement by grouping ProtocolVersion 3.0 with example values. Both terminal and mobile request header tables required 3.0 on 2026-09-15 (lines 60–68, 329–337) and still require it on 2026-12-27 (lines 62–70, 331–339). This identifies the Terminal API protocol. The summary at line 21 also incorrectly suggested that mandatory SDK updates can block transactions. Both guides say transactions will be blocked if mandatory updates are missed (2026-09-15, line 319 and 2026-12-27, line 321).
>
> The terminal host-test threshold, mobile connection effects, Store and Forward prerequisite, iOS capture retry delay and Busy failure remain unchanged (2026-09-15, lines 74, 213–221, 313–315, 343, 382–385, 462–465 and 2026-12-27, lines 76, 215–223, 315–317, 345, 384–387, 466–469).
>
> The wiki identifies two discrepancies in both non-battery P2PE examples. The table names p2peFirmwareVersionNumber while the sample uses p2peFirmwareVersion, and the sample terminalId differs from its header POIID (2026-09-15, lines 140, 150, 185–207 and 2026-12-27, lines 142, 152, 187–209). The examples cannot establish an alternative field contract or a reliable device match.

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's Terminal API diagnosis guide covers health and connectivity checks for a payment terminal, and a separate diagnosis path for Android or iOS Mobile SDK Tap to Pay/card-reader solutions. It can surface offline transactions not yet forwarded to Adyen. The guide explicitly excludes the Mobile Payments app solution. A diagnostic `Response.Result: Success`, normal device status, or reachable host describes the diagnostic request and its reported conditions; it is not proof that a payment was authorized, captured, settled, or delivered.

### Key takeaways · 2026-09-15

- For a physical terminal, send `SaleToPOIRequest` with `MessageCategory: Diagnosis`, a target terminal `POIID`, unique `ServiceID`, and `DiagnosisRequest`. Start with `HostDiagnosisFlag: false` to check terminal condition. If `unconfirmedBatchCount > 0`, Adyen says there may be a network problem; send a further diagnosis with `HostDiagnosisFlag: true` to test reachability of the Adyen host and inspect `HostStatus.IsReachableFlag`. A zero count is a reported queue state, not proof of settlement for any transaction.
- Terminal `POIStatus` reports `GlobalStatus`, communication condition, and printer condition when applicable. `Response.AdditionalResponse` includes battery percentage only for battery-powered terminals; it can also report `unconfirmedBatchCount`, `firmwareVersion`, encoded network profile, assigned `merchantAccount`/`storeId`, and `terminalId`. The terminal ID is a model/serial `POIID`; firmware and optional P2PE component versions are software/version evidence, not terminal identity or payment outcome.
- A P2PE terminal's response additionally supplies manufacturer-provided protocol, SRED, vault and app-manager version data for annual PCI assessment. On UX300 and UX410 only, `tamperStatus: ARS_TRIGGERED` means anti-removal switches fired; the guide says to stop using the terminal immediately.
- For Mobile SDK solutions, `POIID` is the SDK installation ID, not a physical model/serial ID. With `HostDiagnosisFlag: true`, the SDK attempts an Adyen connection for a security scan, forwarding supported stored offline payments and, on iOS only, retrying prior failed captures; false does not connect. These are active diagnostic effects, not guaranteed successful forwarding or capture. `AdditionalResponse` can include `sdkExpiry`, pending count, decoded `storeAndForwardStatus` and `attestationStatus`, plus iOS-only `asyncCaptureStatus`. Mandatory SDK updates can block transactions; iOS capture retry inclusion has a three-minute wait after completion.
- A diagnosis request can fail with `Response.Result: Failure` and `Response.ErrorCondition: Busy` when the terminal or Mobile SDK is already processing another request. The example response's `TX_IN_PROGRESS` message is diagnostic failure information, not a payment-state result. The JSON and Java request examples, including `ProtocolVersion: 3.0`, are examples within the 2026-09-15 website snapshot, not authority for a particular SDK release.

### Detail locators · 2026-09-15

- `Requirements` — Terminal API terminal and Android/iOS Mobile SDK applicability; Mobile Payments app exclusion.
- `Diagnose a payment terminal` > `1. Verify the condition of a terminal` — request header and `DiagnosisRequest.HostDiagnosisFlag`, conditional `POIStatus`/`AdditionalResponse` fields, terminal and P2PE version labels, tamper warning and sample responses.
- `Diagnose a payment terminal` > `2. Verify that the Adyen host system is reachable` — `unconfirmedBatchCount` trigger, true host-diagnosis flag, and `HostStatus.IsReachableFlag`.
- `Diagnose a Mobile SDK solution` — installation-ID `POIID`, online side effects, offline-support condition, security and expiry fields, decoded status objects, iOS-only capture retry and timing.
- `Failed diagnosis request` — Busy failure while another request is being processed.

### Related · 2026-09-15

- Company: [[adyen]]
- Concept: [[adyen-terminal-api]]

## Raw Sources

- [[raw/adyen/docs/point-of-sale/diagnostics/request-diagnosis/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/diagnostics/request-diagnosis/2026-09-15|2026-09-15 Adyen diagnosis guide]]
