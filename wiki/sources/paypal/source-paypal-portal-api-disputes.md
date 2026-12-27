---
title: "PayPal developer portal · Use Disputes API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/disputes"
raw_files:
  - "paypal-new/api/disputes-2026-12-26.md"
  - "paypal-new/api/disputes-2026-07-15.md"
tags: [paypal, disputes]
---

## Overview

The December 26, 2026 guide shows merchants how to retrieve and respond to disputes and verify webhook notifications server-side. It carries SDKv6 and API v6 badges but uses `/v1/customer/disputes` endpoints. A PayPal developer account, configured accounts and environment, and a valid access token are prerequisites.

- Only internal non-receipt or significantly-not-as-described cases enter inquiry. Either party can escalate within 20 days. Accelerated Response gives eligible merchants an initial 10-day evidence window, with exceptions in lines 85–102.
- Seller messages leave inquiries awaiting seller action while evidence remains outstanding (lines 118–122). Missing the response deadline risks automatic closure in the buyer’s favor. For a full refund without a return, accepting liability closes the case in the buyer’s favor and triggers a refund. Check `allowed_response_options.accept_claim.accept_claim_types` in Show dispute details for the available refund options (line 523).
- The table lists no actions for `RESOLVED`, yet the appeal section directs merchants to check for an appeal link after a buyer-favorable resolution (lines 425–426 and 718). Lines 778–790 explain return acknowledgement evidence and exemptions.

## Changes since July 15, 2026

December adds SDKv6 and API v6 badges and explains how outstanding seller evidence affects inquiry status after messaging (December lines 9–13 and 104–122). July proceeds directly from Accelerated Response to dispute retrieval (July lines 93–97) and illustrates `ITEM_RECEIVED` without evidence guidance (July lines 751–771), while December explains acknowledgement-specific evidence requirements and illustrates a multipart `MISSING_ITEMS` request (December lines 780–830).

## Related

- Company [[paypal]]
- Topic [[disputes]]

## Raw Sources

- [[raw/paypal-new/api/disputes-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/api/disputes-2026-07-15|July 15, 2026 comparison snapshot]]
