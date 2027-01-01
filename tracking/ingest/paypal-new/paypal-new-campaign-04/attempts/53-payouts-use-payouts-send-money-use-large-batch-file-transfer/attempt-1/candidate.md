---
title: "PayPal developer portal · Use large-batch file transfer"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payouts/use-payouts/send-money/use-large-batch-file-transfer"
raw_files:
  - "paypal-new/payouts/use-payouts/send-money/use-large-batch-file-transfer-2026-12-26.md"
  - "paypal-new/payouts/large-batch-2026-07-15.md"
tags: [paypal, payouts]
---

## Overview

PayPal Payouts lets businesses pay more than 15,000 PayPal or Venmo recipients with one file through DropZone SFTP. Senders must complete the mandatory SFTP setup steps and set up and fund their PayPal Business account (lines 15–25).

Prepare a UTF-8 `.csv` or `.csv.gz` file per currency with `PAYOUT_SUMMARY` first and one row per payment. Scheduling extends up to seven days ahead. The sandbox has a separate item limit (lines 33–39, 49–52, 180–185 and 215–216).

Test with sandbox credentials and fix errors before uploading with live credentials to `Incoming`. Check `Outgoing` for acknowledgment. ACK confirms readiness for processing only. For NACK, correct errors and upload under a new name. DUPS indicates a reused filename (lines 81–93).

Part reports track progress. The Out or Interim report shows all payment statuses and errors after processing. PayPal returns funds unclaimed within 30 days to the sender. The Final report covers unclaimed payments 31 days after Interim (lines 129–139).

**Conflicting validation guidance.** The field tables allow 256 email subject characters and 30 reference ID characters including underscores and hyphens. The error table gives 255 and 63 respectively and specifies alphanumeric IDs. The item table allows `PAYOUT_VENMO` with a US mobile number or Venmo handle, while `INVALID_FIRST_COLUMN` specifies only `PAYOUT` for items. The Venmo Holler URL is deprecated (lines 53, 68–75, 198 and 207–208).

## Related July 15, 2026 guide

The July and December guides have different URLs. July describes unlimited recipients, parts of up to 500,000 records and a NACK for matching content sent within seven days (July lines 9, 25 and 223), while December describes more than 15,000 recipients, processing in sections and duplicate filename checks without specifying those July limits or the duplicate-content rule (December lines 15, 135 and 178–188).

## Related

- Company [[paypal]]
- Topic [[paypal-payouts]]

## Raw Sources

- [[raw/paypal-new/payouts/use-payouts/send-money/use-large-batch-file-transfer-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/payouts/large-batch-2026-07-15|July 15, 2026 related guide, different URL]]
