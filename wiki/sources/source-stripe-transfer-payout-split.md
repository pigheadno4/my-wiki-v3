---
title: "Stripe — Transfer and Payout Split for API Version 2017-04-06"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/transfer-payout-split"
raw_files:
  - "stripe-transfer-payout-split-2026-11-07.md"
tags: [stripe, connect-transfers]
---

## Overview

The migration guide captured on November 7, 2026 described the split effective with Stripe-Version `2017-04-06`. Connect movements between Stripe accounts used `/v1/transfers`, while movements from Stripe to a bank account or debit card used `/v1/payouts`. Existing integrations did not need to upgrade for this change (L7–L16).

## Key takeaways and detail locators

- The split removed the payout-specific fields `method`, `status`, `type`, `bank_account`, `card`, `failure_message` and `failure_code` from Transfers. It also removed `application_fee` and `description`. The guide recommended `metadata` for additional Transfer information (L17–L26).
- When creating a Transfer on this version, only a charge could serve as `source_transaction`. Application fees, adjustments and other non-charge transactions no longer qualified (L37).
- Compared with legacy Transfers, Payouts omitted `reversals`, `reversed`, `application_fee`, `destination_payment`, `source_transaction` and `description`. The guide recommended `metadata` for additional Payout information and directed readers to the payout status in place of `reversed` (L27–L33).
- For Payouts, `date` became `arrival_date`. To use the default bank account or debit card, integrations omitted `destination` instead of sending `destination=default_for_currency` (L34–L35).
- The guide specified `POST /v1/payouts/:id/cancel` for cancellation. A canceled payout had status `canceled` and exposed the resulting balance transaction through `cancellation_balance_transaction` (L36).
- The payout equivalents of legacy `transfer.*` events were `payout.created`, `payout.failed`, `payout.reversed`, `payout.paid` and `payout.updated`. Transfers stopped generating `transfer.paid` and `transfer.failed` (L38–L39).
- Payout balance transaction types were `payout`, `payout_failure` and `payout_cancel`. Transfer types were `transfer` and `transfer_refund` (L40–L41).
- On Accounts, `transfers_enabled` became `payouts_enabled`, `transfer_schedule` became `payout_schedule` and `transfer_statement_descriptor` became `payout_statement_descriptor` (L42–L45).
- API version `2017-04-06` did not represent transfers to the deprecated Recipients API. The guide directed users to a legacy API version to access those transfers (L46).

## Related

- [[stripe]]
- [[stripe-connect-transfers]]

## Raw Sources

- [[raw/stripe-transfer-payout-split-2026-11-07|transfer-payout-split · 2026-11-07]]
