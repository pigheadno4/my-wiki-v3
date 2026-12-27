---
title: "PayPal developer portal · Use payouts to Venmo"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payouts/use-payouts/venmo"
raw_files:
  - "paypal-new/payouts/use-payouts/venmo-2026-12-26.md"
  - "paypal-new/payouts/venmo-2026-07-15.md"
tags: [paypal, payouts]
---

## Overview

Venmo payouts are available only in the US. Senders can identify recipients by mobile number, email address or Venmo handle. Recipients without Venmo receive a text prompting them to create an account and claim the payout. The sender’s message appears in the recipient’s feed under the recipient’s privacy settings (lines 16 and 32–36).

Complete the payout prerequisites for each method.

- After integrating the Payouts API, set `recipient_wallet` to `Venmo`, match `recipient_type` to the identifier, put that identifier in `receiver` and add a `note`. For handles, use `USER_HANDLE` (lines 56–61).
- After enabling Payouts Web, enter `Venmo` in the payment file’s **Recipient Wallet** column and include a **Message to recipient**. A blank wallet cell defaults to PayPal (lines 88–90).
- For large batches, set up a DropZone account and use `PAYOUT_VENMO` items in the CSV file for secure FTP transfer (lines 98–102).

## Related July 15, 2026 guide

The July and December guides have different URLs (July line 1, December line 1). July introduces mobile numbers and email, then describes handles separately (July lines 9–11 and 37). December lists all three identifiers together in the opening paragraph (December line 16).

## Related

- Company [[paypal]]
- Topic [[paypal-payouts]]

## Raw Sources

- [[raw/paypal-new/payouts/use-payouts/venmo-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/payouts/venmo-2026-07-15|July 15, 2026 related guide, different URL]]
