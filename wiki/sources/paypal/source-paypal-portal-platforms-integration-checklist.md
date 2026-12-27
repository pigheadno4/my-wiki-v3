---
title: "PayPal developer portal · Integration checklist"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/integration-checklist"
raw_files:
  - "paypal-new/platforms/integration-checklist-2026-12-26.md"
  - "paypal-new/platforms/integration-checklist-2026-07-15.md"
tags: [paypal, platforms]
---

## Overview

Platforms must be approved partners to go live. Complete the checklist before contacting the assigned PayPal representative for review. Send `API_Calls.txt` and `Integration_Checklist.txt` with API requests and responses, sandbox evidence, recording links and questionnaire answers (lines 19–51, 69–94, 221).

- Document two completed sandbox sales. A refund is mandatory for delayed disbursement and a completed sale using a billing agreement ID is mandatory for billing agreements (lines 53–67).
- Lines 122–130 ask about seller readiness, permissions and PPCP vetting before enabling payments. Confirm `SUBSCRIBED` even in sandbox.
- **Warning:** Buyer checkout question 9 discusses shipping selection under a no-shipping condition and specifies both `PAY_NOW` and `CONTINUE` for `user_action` (lines 173–177). The JavaScript SDK version is unspecified (lines 134–141).

## Changes since July 15, 2026

July line 20 said the remaining checklist items could go in another file. December line 30 explicitly directs partners to put them in a second file and send both files. The conflicting checkout instructions persist from July lines 161–165 to December lines 173–177.

## Related

- Company [[paypal]]
- Topic [[paypal-platforms]]

## Raw Sources

- [[raw/paypal-new/platforms/integration-checklist-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/integration-checklist-2026-07-15|July 15, 2026 comparison snapshot]]
