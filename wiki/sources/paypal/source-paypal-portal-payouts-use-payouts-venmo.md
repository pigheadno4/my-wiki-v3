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

Venmo payouts are limited to the US and USD. The [[source-paypal-portal-payouts-use-payouts-overview|overview]] limits notifications to mobile and requires a US mobile number. This guide lists mobile numbers, emails and handles for API recipients. The [[source-paypal-portal-api-payouts|API guide]] gives conflicting recipient-type instructions. The [[source-paypal-portal-payouts-use-payouts-send-money-use-web-ui|Web UI]] and [[source-paypal-portal-payouts-use-payouts-send-money-use-large-batch-file-transfer|large-batch]] field tables specify a US mobile number or handle, although the Web UI example uses email. The large-batch validation table also conflicts with the `PAYOUT_VENMO` row instruction. Recipients without Venmo receive a text prompting them to create an account and claim the payout. The sender’s message appears in the recipient’s feed under the recipient’s privacy settings (lines 16 and 32–36).

Complete the payout prerequisites for each method.

- After integrating the Payouts API, set `recipient_wallet` to `Venmo`, match `recipient_type` to the identifier, put that identifier in `receiver` and add a `note`. For handles, use `USER_HANDLE` (lines 56–61).
- After enabling Payouts Web, include a **Recipient Wallet** column and a message for each Venmo recipient. This guide calls the wallet Venmo, while the [[source-paypal-portal-payouts-use-payouts-send-money-use-web-ui|December Web UI field table and CSV example]] use `VENMO`. A blank wallet cell defaults to PayPal (lines 88–90).
- For large batches, set up a DropZone account and use `PAYOUT_VENMO` items in the CSV file for secure FTP transfer (lines 98–102).

## Related July 15, 2026 guide

The July and December guides have different URLs (July line 1, December line 1). July introduces mobile numbers and email, then describes handles separately (July lines 9–11 and 37). December lists all three identifiers together in the opening paragraph (December line 16).

## Related

- Company [[paypal]]
- Topic [[paypal-payouts]]

## Raw Sources

- [[raw/paypal-new/payouts/use-payouts/venmo-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/payouts/venmo-2026-07-15|July 15, 2026 related guide, different URL]]
