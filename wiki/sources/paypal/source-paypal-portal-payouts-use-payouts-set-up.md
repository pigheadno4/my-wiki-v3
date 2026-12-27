---
title: "PayPal developer portal · Set up accounts and environment for payouts"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payouts/use-payouts/set-up"
raw_files:
  - "paypal-new/payouts/use-payouts/set-up-2026-12-26.md"
tags: [paypal, payouts]
---

## Overview

The December 26, 2026 guide covers sender setup for PayPal Payouts through Web UI file upload, large-batch SFTP transfer and the Payouts API.

- Web UI senders request Payouts access and can upload files after activation (lines 17–19).
- SFTP senders ask PayPal to enable Payouts and onboard them to DropZone. Setup may take up to 48 hours. PayPal sends credentials by encrypted email. Lines 30–56 cover password and SSH authentication and separate sandbox and production hosts.
- For API testing, developers create a sandbox Merchant app against a business account, configure a server webhook listener and retrieve the app’s client ID and secret. The default sandbox business account sends payouts and the personal account receives them (lines 58–76).

For live use, senders need a verified PayPal Business account. They verify identity and email, link a bank account or credit card, then separately request Payouts activation from PayPal support. The guide directs senders to transfer funds into their PayPal balance to cover payouts (lines 80–100).

## Integration detail

For an end-to-end sandbox test, developers check that funds move from the business account to the personal PayPal account. For a Venmo payout, the guide calls for checking that funds leave the business account (line 76).

## Related

- Company [[paypal]]
- Topic [[paypal-payouts]]

## Raw Sources

- [[raw/paypal-new/payouts/use-payouts/set-up-2026-12-26|December 26, 2026 website snapshot]]
