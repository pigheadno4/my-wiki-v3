---
title: "Stripe — Adds RTP and FedNow as US bank transfer network types for cash balance transactions"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-bank-transfers]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/rtp-fednow-support-us-bank-transfer-network-types"
raw_files:
  - "stripe-changelog-endive-2026-10-28-rtp-fednow-support-us-bank-transfer-network-types-2026-12-29.md"
---

## December 29, 2026 · Adds RTP and FedNow as US bank transfer network types for cash balance transactions

Stripe API `2026-10-28.endive` adds `rtp` and `fednow` to the open response enum `funded.bank_transfer.us_bank_transfer.network` on Cash Balance Transactions. The new values appear only when the upstream banking partner classifies the transfer as RTP or FedNow.

The previously documented values were `ach`, `domestic_wire_us` and `swift`. Existing transactions are unaffected. Integrations that read this field and cannot handle unknown enum values should accept both additions. The release documents network identification on incoming transfers, without establishing account eligibility or the ability to select either network.

The change tables list additions for REST, Python, PHP, Node.js and Go. Stripe says the Ruby, Java and .NET SDKs are unaffected. For a REST upgrade, check the API version in Workbench, upgrade to the corresponding SDK or send `Stripe-Version: 2026-10-28.endive` without an SDK, upgrade webhook endpoint versions and test the integration, including Connect if used.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-rtp-fednow-support-us-bank-transfer-network-types-2026-12-29|Adds RTP and FedNow as US bank transfer network types for cash balance transactions, December 29]] · What’s new and Impact, lines 7–15. Changes, lines 17–59. Upgrade, REST API lines 63–72 and language-specific instructions lines 74–149.

## Related

[[stripe]] · [[stripe-bank-transfers]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-rtp-fednow-support-us-bank-transfer-network-types-2026-12-29|December 29, 2026 · Adds RTP and FedNow as US bank transfer network types for cash balance transactions]]

