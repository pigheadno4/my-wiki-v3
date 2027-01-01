---
title: "November 2026 Express Dashboard customization"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/customize-express-dashboard"
raw_files:
  - "stripe-connect-customize-express-dashboard-2026-12-29.md"
  - "stripe-connect-customize-express-dashboard-2026-11-07.md"
tags: [stripe, connect, express-dashboard, branding, transfers]
---

## December 29, 2026 · Customize the Express Dashboard

Platforms can customize branding, feature visibility and transaction descriptions in the Express Dashboard for connected accounts. For destination charges, follow the PaymentIntent’s `latest_charge` to its Transfer. For separate charges and transfers, start with the Transfer.

- Use the Transfer’s `destination_payment` ID with Update Charge and set `Stripe-Account` to the connected account’s ID. The description becomes visible on that account’s Charge after the field is written.
- Preview feature changes in a sandbox with a test connected account before going live. When Stripe bears connected-account negative balances, platforms cannot disable **View payments**, **Issue refunds**, **Manage disputes** or **Top up refunds and disputes balance**. Pricing and eligibility can also affect visibility.

On November 7, 2026, the destination-charge instructions linked the latest charge to `#payment_intent_object-charges`. On December 29, 2026, they explicitly named `latest_charge` and linked to `#payment_intent_object-latest_charge` (both captures, line 61). Both curl examples changed `CONNECTEDACCOUNT_ID` to `CONNECTED_ACCOUNT_ID` (both captures, lines 71 and 91). The destination payment update and connected-account header requirements stayed the same (both captures, lines 62–66 and 83–86).

Evidence — [[raw/stripe-connect-customize-express-dashboard-2026-12-29|Customize the Express Dashboard, December 29]] · Lines 11–47 cover branding and feature controls, lines 49–97 cover transaction descriptions, and lines 99–109 cover email and first-payout SMS settings.

Related — [[stripe]] · [[stripe-connect-express-dashboard]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-connect-customize-express-dashboard-2026-12-29|December 29, 2026 · Customize the Express Dashboard]]

- [[raw/stripe-connect-customize-express-dashboard-2026-11-07|Express Dashboard customization, captured 2026-11-07]]
