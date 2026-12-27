---
title: "Stripe — ACH NOC and SEC handling for Treasury for platforms v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/noc-sec-handling"
raw_files:
  - "stripe-treasury-connect-legacy-v1-moving-money-noc-sec-handling-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## Overview

The November 7, 2026 guide described how legacy Treasury for platforms v1 handled ACH Notifications of Change (NOCs) and selected Standard Entry Class (SEC) codes by receiving account ownership. Stripe warned against building new v1 integrations because v1 lacked many features introduced in Treasury for platforms v2 (L9–L15, L47–L56).

## Key takeaways and detail locators

- A receiving financial institution could send an NOC with corrected destination account information. ACH rules required Stripe to update saved information. Stripe automatically updated the relevant `PaymentMethod` or `BankAccount` and sent a webhook. Platforms could monitor these events to notify users or update their own records (L13–L15).
- All three documented corrections changed `fingerprint`. Account number corrections also changed `account_number` and `last4`, routing corrections changed `routing_number`, and account use corrections changed `account_type` (L21–L25).
- Stripe did not process NOCs for `OutboundPayment` objects created with inline `destination_payment_method_data` because there was no saved `PaymentMethod` or `BankAccount` to update (L27).
- For v2 `Accounts`, Stripe directed platforms to listen to v1 events because Events v2 lacked thin events corresponding to these snapshot events (L17–L19).
- Updating a `PaymentMethod` triggered `payment_method.updated`. For either object type, attachment to a `Customer` for `OutboundPayment` triggered `customer.source.updated`. Direct attachment to a Stripe account for `InboundTransfer` or `OutboundTransfer` triggered `account.external_account.updated` (L29–L43).
- Stripe also emailed the platform when its primary external `BankAccount` changed. It excluded external accounts attached to connected accounts’ Stripe accounts or to `Customer` objects from email notifications (L45).
- Treasury selected the SEC code by the receiving account’s owner type. The guide directed platforms to specify `destination_payment_method_data.us_bank_account.account_holder_type` when making an `OutboundPayment` or setting up a stored `PaymentMethod`. An `OutboundPayment` used `CCD` for a company and `PPD` for an individual (L49–L54, L58–L65).
- The guide restricted `InboundTransfer` and `OutboundTransfer` to accounts owned by the FinancialAccount owner with owner type `company`. Both used `CCD` (L56–L63).

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-moving-money-noc-sec-handling-2026-11-07|treasury/connect/legacy/v1/moving-money/noc-sec-handling · 2026-11-07]]
