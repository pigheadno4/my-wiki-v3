---
title: "PayPal developer portal · Use Web UI"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payouts/use-payouts/send-money/use-web-ui"
raw_files:
  - "paypal-new/payouts/use-payouts/send-money/use-web-ui-2026-12-26.md"
  - "paypal-new/payouts/web/overview-2026-07-15.md"
tags: [paypal, payouts]
---

## Overview

Payouts Web UI lets businesses send up to 5,000 payments per CSV file to PayPal accounts and Venmo users. Senders must complete the mandatory setup steps and set up and fund their PayPal Business account (lines 16–30).

Use one currency per file and one row per recipient. Preserve column order and equal row lengths, leaving unused optional fields blank. Recipient notes are required for Venmo and optional for PayPal, with a 400-character limit. The Venmo Holler URL is deprecated (lines 47–52 and 60–65).

**Warning:** The first sample uses unequal column counts and a Venmo email address, although the identifier table specifies a US mobile number or Venmo handle for Venmo (lines 34–37, 45 and 63).

After upload, acknowledge consent and select **Continue** for validation and review. **Send Payout** submits the file. If the business has configured a payout approval flow, an approver must approve the payout. Reuploading the same file within 30 days triggers a duplicate warning (lines 71–86). Track individual payments in **Activity**. After a successful optional sandbox test, update the file with actual payouts and upload it to the live account (lines 69 and 88–103).

## Related July 15, 2026 guide

The July and December guides have different URLs. July directs senders through Money → Send Money → Make a Mass Payment (July lines 60–63), while December uses Business Tools → Make Payments → Payouts → Get Started and describes the approval step for accounts with a configured payout approval flow (December lines 71–81).

## Related

- Company [[paypal]]
- Topic [[paypal-payouts]]

## Raw Sources

- [[raw/paypal-new/payouts/use-payouts/send-money/use-web-ui-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/payouts/web/overview-2026-07-15|July 15, 2026 related guide, different URL]]
