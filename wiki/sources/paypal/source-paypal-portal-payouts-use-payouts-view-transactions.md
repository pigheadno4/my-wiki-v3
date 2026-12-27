---
title: "PayPal developer portal · View reports and transaction logs"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payouts/use-payouts/view-transactions"
raw_files:
  - "paypal-new/payouts/use-payouts/view-transactions-2026-12-26.md"
  - "paypal-new/payouts/view-transactions-2026-07-15.md"
tags: [paypal, payouts]
---

## Overview

PayPal Business account holders can use payout reports and transaction logs for reconciliation, compliance and troubleshooting. The activity report lists account transactions and lets users customize the fields (lines 16–28).

- Contact PayPal to enable each balance report. The settlements report covers sent and refunded payouts. The transaction details report covers all payout transactions except declines. Both exclude declined payments. To trace a payout, filter the **PayPal Reference ID** column using the activity report’s **Transaction ID** (lines 52–79).
- In PayPal’s example, `T1503` marks a temporary hold on the payout amount and fees. `T1105` marks release of the hold when the batch completes. Declines may leave a higher final balance than during the hold (lines 38–50).
- For large-batch file transfers, download CSV stage reports from the DropZone SFTP `Outgoing` folder using your credentials (lines 83–91).
- Under **Activity → All transactions**, filter by **Payouts**. The default is 30 days, with searches available for the last three years. Download a payout’s CSV or TXT log for individual payment details, including the exchange rate, fee and totals in both currencies if conversion was required (lines 93–115). Lines 117–169 list error and reason codes. Only `UNCLAIMED` items can be cancelled (line 125).

## Related July 15, 2026 guide

The guides have different URLs. July describes opening `BatchLog.txt` from Mass Payment Details (July lines 5 and 31–33), while December describes CSV and TXT downloads from transaction details (December lines 12 and 111–113). July describes both `ITEM_CANCELLATION_FAILED` and `ITEM_ALREADY_CANCELLED` as already cancelled (July lines 42–43), while December distinguishes a failed cancellation from an already cancelled item (December lines 123–124).

## Related

- Company [[paypal]]
- Topic [[paypal-payouts]]

## Raw Sources

- [[raw/paypal-new/payouts/use-payouts/view-transactions-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/payouts/view-transactions-2026-07-15|July 15, 2026 related guide, different URL]]
