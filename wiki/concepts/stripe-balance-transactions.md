---
title: "Stripe Balance Transactions"
type: concept
category: technology
tags: [stripe, stripe-balance-transactions]
---

## Overview

Stripe Balance Transactions record how individual transactions affect a Stripe balance, including the gross amount, fees, net impact and availability of net funds. See [[source-stripe-api-balance-transactions-object#December 29, 2026 · The Balance Transaction object|The Balance Transaction object]].

## December 2026 documentation

- [[source-stripe-api-balance-transactions-list#December 29, 2026 · List all balance transactions|List all balance transactions]] — Stripe API v1 list reference for `GET /v1/balance_transactions` and the restriction on combining `payout` and `source` filters.

- [[source-stripe-api-balance-transactions-object#December 29, 2026 · The Balance Transaction object|The Balance Transaction object]] — Stripe Balance Transaction object reference for interpreting `exchange_rate` in each currency’s smallest unit when reconciling converted amounts.
