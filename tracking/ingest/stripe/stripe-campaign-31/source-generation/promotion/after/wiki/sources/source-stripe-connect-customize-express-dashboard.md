---
title: "November 2026 Express Dashboard customization"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/customize-express-dashboard"
raw_files:
  - "stripe-connect-customize-express-dashboard-2026-11-07.md"
tags: [stripe, connect, express-dashboard, branding, transfers]
---

## November 2026 Express Dashboard customization

The November 7, 2026 [[stripe|Stripe]] guide describes Express Dashboard branding and feature controls. Set the platform's business name, icon and theme in branding settings. Preview feature changes in a sandbox with a test connected account before making them live. **Collect eventually due requirements** lets connected accounts view and submit missing `eventually_due` requirements, including through remediation links (raw lines 9–32).

When Stripe is responsible for connected-account negative balances, the guide says the platform cannot disable **View payments**, **Issue refunds**, **Manage disputes** or **Top up refunds and disputes balance**. Other product settings, including pricing or eligibility, can independently affect what appears (raw lines 34–47).

### Transaction descriptions

For destination charges, locate the PaymentIntent's latest Charge and follow it to its Transfer. For separate charges and transfers, start from the Transfer. Its `destination_payment` identifies the payment on the connected account. Use that ID with Update Charge and set `Stripe-Account` to the connected account to change the description visible there. This update applies to the connected-account destination Charge. The guide illustrates the API request without showing a live dashboard change (raw lines 49–97).

The guide separates Connect email settings from SMS. Stripe says first-payout SMS applies to Express Dashboard accounts in certain countries. Platforms can toggle the notification, and the capture lists no countries (raw lines 99–109).

## Related Pages

- [[source-stripe-api-accounts#November 2026 Accounts v1 legacy Connect guide]] — Legacy Express account context.
- [[source-stripe-connect-accounts-v2-connected-account-configuration#Dashboard and KYC]] — Separate Accounts v2 Dashboard and collection settings.
- [[source-stripe-api-transfers-object#Transfer fields for funding and reconciliation]] — Transfer destination payment field.
- [Express Dashboard](https://docs.stripe.com/connect/express-dashboard.md) — Dashboard overview.

## Raw Sources

- [[raw/stripe-connect-customize-express-dashboard-2026-11-07|Express Dashboard customization, captured 2026-11-07]]
