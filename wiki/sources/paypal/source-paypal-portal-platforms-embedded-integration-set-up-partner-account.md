---
title: "PayPal developer portal · Set up a partner account for embedded integration"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/embedded-integration/set-up-partner-account"
raw_files:
  - "paypal-new/platforms/embedded-integration/set-up-partner-account-2026-12-26.md"
  - "paypal-new/platforms/embedded-integration/set-up-partner-account-2026-07-15.md"
tags: [paypal, embedded-integration]
---

## Overview

Partners configure accounts for embedded merchant onboarding. Each Partner Delegated Merchant Account (PDMA) inherits its parent org account’s properties, including pricing and settlement type. The partner manages the PDMA on the merchant’s behalf. The PDMA, the merchant’s separate primary business account and the optional partner fee account each require a confirmed bank account (lines 27–38).

Submit the platform information form for PayPal’s review. PayPal Complete Payments requires partner approval. Unapproved API calls return `401 Unauthorized`, but partners can test with sandbox credentials before approval (lines 67–69).

The embedded setup guide calls this a Platform REST app (line 73). For embedded integration, the linked [[source-paypal-portal-platforms-create-account|account configuration guide]] directs partners to select **Merchant** under **Type** to choose their sandbox API caller account (lines 23–29). Obtain the credentials, then set up the live account. Share logo URLs with your PayPal account manager (lines 73–77).

## Changes since July 15, 2026

July describes two merchant accounts and says PayPal creates a linked PDMA when onboarding finishes (July lines 13–20). December replaces that account overview with partner and merchant account roles, PDMA inheritance, confirmed bank account requirements and a relationship diagram, without repeating the creation timing (December lines 19–59).

## Related

- Company [[paypal]]
- Topic [[paypal-embedded-integration]]

## Raw Sources

- [[raw/paypal-new/platforms/embedded-integration/set-up-partner-account-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/embedded-integration/set-up-partner-account-2026-07-15|July 15, 2026 comparison snapshot]]
