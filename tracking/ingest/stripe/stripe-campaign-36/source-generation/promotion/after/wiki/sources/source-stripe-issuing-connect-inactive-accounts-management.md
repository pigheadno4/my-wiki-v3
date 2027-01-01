---
title: "Stripe Connect Issuing inactivity offboarding and reactivation"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/connect/inactive-accounts-management"
raw_files:
  - "stripe-issuing-connect-inactive-accounts-management-2026-11-07.md"
tags: [stripe, issuing, connect, inactivity]
---

## Overview

The November 2026 [[stripe|Stripe]] guide describes disabling Issuing for inactive connected accounts globally and sending inactivity-loss notices. This is an account-level decision. The guide says all Cardholders and Cards within an affected account are inactive and gives no process for individual Cardholders or Cards. See [[stripe-issuing#Overview|Issuing]] (raw lines 9–15 and 34–36).

## Criteria and advance warning

The dedicated guide says no authorized card transactions for 395 days. For accounts with additional capabilities, it also requires no Payments or Treasury for platforms transactions during that period and a Financial Account balance of 9.99 or less in the applicable local currency (raw lines 13–15).

Stripe documents advance notice through `capability.updated` or `account.updated` with `card_issuing.activity` in the requirements hash, 30 days in the US and 60 days in the UK and Europe. Qualifying Issuing activity during that time can prevent closure. The guide recommends alerting users after the event and waiting to request Issuing until users express interest. No advance window for other regions is specified. See [[source-stripe-api-capabilities#Event|Capability events]] (raw lines 17–21 and 27–32).

## Capability loss and reactivation

Stripe marks `card_issuing` as `inactive`. Associated card authorizations decline, while Payments and Treasury for platforms capabilities remain unaffected. The dedicated guide says to re-collect the connected account's terms acceptance and pass the new date and IP in Accounts API `tos_acceptance`. It says previously created cards become active again on reactivation. The separate [[source-stripe-api-accounts-update#Onboarding and field restrictions|Accounts v1 Update reference]] limits those updates to application-collected accounts (raw lines 23–25).

## Separate Dashboard guidance

The [[source-stripe-connect-dashboard-review-actionable-accounts#Inactive accounts and Issuing|Connect Dashboard review guide]] says no completed card transactions, lists the Payments/Treasury and USD 9.99 balance conditions together, and describes the platform re-signing for the account. Its separate monitoring recommendation uses 365 days without authorized Issuing transactions. The dedicated guide's authorized-transaction and local-currency criteria and connected-account acceptance are separately attributed. The raw captures leave the overlap unresolved (Dashboard review raw lines 98–108; dedicated guide raw lines 13–25).

## Raw Sources

- [[raw/stripe-issuing-connect-inactive-accounts-management-2026-11-07|November 7, 2026 capture]]
