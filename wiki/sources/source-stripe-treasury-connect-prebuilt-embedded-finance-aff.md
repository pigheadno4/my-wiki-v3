---
title: "Stripe — Administrative facilitation fee"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/prebuilt-embedded-finance/aff"
raw_files:
  - "stripe-treasury-connect-prebuilt-embedded-finance-aff-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described how Stripe calculated and paid an administrative facilitation fee (AFF) to eligible US Connect platforms for administrative services related to their connected accounts’ financial accounts (L7–L13).

## Key takeaways and detail locators

- Eligibility was limited to eligible US platforms. Platforms were directed to contact Stripe to add AFF to their contract (L8–L13).
- At 23:59:59 UTC each day, Stripe recorded each financial account’s end-of-day balance, counting negative balances as 0 USD. It multiplied the sum of those balances by the Effective Federal Funds Rate (EFFR) less the contractually negotiated number of basis points, divided by 360 and rounded the daily fee to the nearest cent (L17–L24).
- Stripe used the 50th percentile EFFR published by the Federal Reserve Bank of New York and carried forward the previous business day’s rate on non-business days. The daily fee was 0 USD when EFFR fell below the negotiated deduction. The three-day example used 275 basis points for illustration (L23–L35).
- Stripe paid the previous month’s daily fees without compounding by the fourth of each month (L37–L39).
- Platforms could reconcile payouts in the Dashboard under **Transactions** > **All Activity** > **Financial Accounts** using the label **Treasury for platforms - Administrative Facilitation Fee** and the relevant date range. The downloadable **Financial account balance summary** report showed each account’s daily closing balance, EFFR and fee amount (L41–L45).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-prebuilt-embedded-finance-aff-2026-11-07|treasury/connect/prebuilt-embedded-finance/aff · 2026-11-07]]
