---
title: "Stripe — Accounting Integrations and QuickBooks Exports"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/accounting-integrations"
raw_files:
  - "stripe-accounting-integrations-2026-11-07.md"
tags: [stripe, accounting, quickbooks, payouts, connect]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes a QuickBooks Desktop-compatible IIF export for payments, refunds, fees and [[stripe-payouts|payouts]]. Download it from **Legacy exports** in the Stripe Dashboard. QuickBooks Online cannot import IIF. Stripe directs Online users to third-party accounting integrations for imports. It also links the Stripe Connector for NetSuite and accounting apps.

## Import and merge

- The IIF creates up to nine named Stripe accounts when they are absent. An existing account with a conflicting account type causes a QuickBooks error. The guide says to match the account type to the IIF and to back up QuickBooks before importing.
- The IIF uses MM/DD/YYYY, and its date range uses the Stripe account timezone. QuickBooks uses the operating system’s date format, which can be changed temporarily for an import.
- If you merge imported and existing QuickBooks accounts, they must be at the same account level. Rename the account you are discarding to match the exact name of the retained account and confirm. The records move into the retained account. The guide says to repeat the merge after each new import.

## Connect scope

Platform owners with Custom accounts can export IIF from the connected account’s Dashboard. For platforms creating charges on behalf of those accounts and generating 1099s, the capture describes mapping **Stripe Third-Party Account** after enabling the QuickBooks 1099 preference. Its mapping example is historical documentation from this capture. The instructions name the 1099-MISC wizard and Box 7 for nonemployee compensation (raw lines 62–73).

- [[source-stripe-api-tax-reporting-forms-list]] — List Tax Reporting Forms using the API’s documented filters.

- [[source-stripe-api-tax-reporting-forms-object]] — Tax Reporting Form object states and filing-field scope.

- [[stripe-tax-reporting-forms]] — Separate Tax Reporting Forms API topic, including form state, retrieval and PDF.

## Detail locators

- Desktop and Online paths appear at raw lines 11–17, account table and import error at raw lines 19–37, date handling at raw lines 39–47, and merge steps at raw lines 49–60.

## Related

- [[source-stripe-payouts-reconciliation|Payout reconciliation]] covers the transactions in an automatic payout.
- [[stripe-apps]] provides platform context for the linked app marketplace.

## Raw Sources

- [[raw/stripe-accounting-integrations-2026-11-07|Stripe accounting integrations guide, captured November 7, 2026]]
