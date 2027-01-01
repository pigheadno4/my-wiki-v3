---
title: "Stripe — Moving money into financial accounts with Treasury for platforms v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/moving-money-into-financial-accounts"
raw_files:
  - "stripe-treasury-connect-legacy-v1-moving-money-moving-money-into-financial-accounts-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## Overview

The November 7, 2026 guide described how legacy Treasury for platforms v1 integrations could add funds to financial accounts, reverse eligible received credits and test incoming money flows.

## Key takeaways and detail locators

- Stripe warned against building a new v1 integration because the legacy version lacked many features introduced in [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md). (L9–L11)
- Both `InboundTransfer` and `ReceivedCredit` could add funds to a financial account. Only some received credits could be reversed. Reversing one created a `CreditReversal` object. (L13)
- Creating a test `ReceivedCredit` added funds to a test financial account balance for experimenting with other money movements. The `InboundTransfer` test endpoints let developers check how their business logic responded to specific transfer state changes. (L15)
- The guide linked to separate instructions for [InboundTransfer](https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/into/inbound-transfers.md), [ReceivedCredit](https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/into/received-credits.md) and [CreditReversal](https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/into/credit-reversals.md) objects. (L19–L21)

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-moving-money-moving-money-into-financial-accounts-2026-11-07|treasury/connect/legacy/v1/moving-money/moving-money-into-financial-accounts · 2026-11-07]]
