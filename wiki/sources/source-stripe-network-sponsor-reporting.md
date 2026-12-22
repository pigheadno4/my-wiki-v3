---
title: "Stripe — Network sponsor reporting"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/network-sponsor-reporting"
raw_files:
  - "stripe-network-sponsor-reporting-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## Overview

The November 7, 2026 guide describes five CSV reports Stripe delivers to network sponsors over SFTP. They cover settlement, clearing, dispute events, transaction summaries and merchant information. The Clearing Transaction Detail Report lists charges and refunds. Some listed transactions might later fail in clearing, so the report cannot be reconciled against reports counting successfully settled transactions. Its presentment-currency amounts cannot be used to reconcile to cash.

## Key takeaways and detail locators

- **Network sponsor reporting**, **CSV** and **Amounts** — Filenames are customizable. Files include headers and use UTC dates in `YYYY-MM-DD` format. Amounts are integers in the currency’s smallest unit, accompanied by a three-letter currency code. The CSV section describes quoting and blank fields.
- **Backward compatibility** — Stripe considers adding rightmost CSV columns and adding values to `type` fields backward compatible.
- **Daily Settlement Report → Fields** — The same-day report summarizes Visa and Mastercard transactions by reconciliation window. Each row identifies the network, settlement service, processing date, cycle and transaction type. Positive amounts represent money flowing to Stripe. Visa `second_chargeback` includes prearbitration withdrawals.
- **Clearing Transaction Detail Report** — The daily report covers charges and refunds that might subsequently fail in clearing. It cannot be reconciled against reports counting successfully settled transactions. The clearing date reflects when Stripe created the clearing attempt internally and may differ from the eventual processing date. Presentment-currency amounts cannot be used to reconcile to cash.
- **Dispute Events Report → Fields** — Daily transaction-level records use the incoming record date and cover retrievals, chargebacks, representments, reversals and prearbitration. Fields include the chargeback amount, currency and raw Visa or Mastercard reason code.
- **Transaction Summary Report → Fields** — Daily, weekly or monthly reports aggregate counts and amounts by merchant, transaction type and presentment currency. The date range includes both endpoints. Refunds and chargebacks count in the period when they occur, regardless of the original transaction date.
- **Merchant Report → Available Fields** — Merchants enter the report once they have settled three live transactions. Daily and weekly reports contain changes only. Monthly and quarterly reports contain the full portfolio. Events cover onboarding, updates and offboarding. Updated rows retain all merchant information. Field selection and order can vary with sponsor requirements and country of operation.

> **Warning** — The samples under **Clearing Transaction Detail Report → Sample** and **Dispute Events Report → Sample** appear to reverse `merchant` and `card_number` relative to their headers and field definitions. The clearing sample also places a Mastercard value under `raw__visa_moto`, which the field definition reserves for Visa. Under **Merchant Report → Available Fields**, `representative_last_name` is described as a first name and `email` as an MCC. The capture does not resolve these discrepancies.

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-network-sponsor-reporting-2026-11-07|network-sponsor-reporting · 2026-11-07]]
