---
title: "Stripe Financial Connections Hosted Relink"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/relink/hosted"
raw_files:
  - "stripe-financial-connections-relink-hosted-2026-11-07.md"
tags: [stripe, financial-connections, relink, dashboard]
---

## November 2026 Financial Connections hosted relink

The Dashboard workflow asks Stripe to email customers a link to repair the data connection or tokenized account number (TAN) of a previously linked Financial Connections Account. An inactive account cannot provide new data from the institution, and some payments might fail. The guide states there is no additional fee for repairing a previously linked account.

### Check eligibility and request relink

The account must be inactive, have an expected deactivation within 30 days, or have a TAN expected to expire within 30 days. It must not have received a Stripe-hosted relink request in the last 48 hours, unless the prior request is complete. Association can be with a Customer, a customer-configured Account or, for a Connect platform, a connected Account. Provide a recipient email. For a Customer, open the account holder details and select the Customer ID to add or update its address.

In **Financial Connections > Accounts**, select the applicable accounts, or open the overflow menu on one account. Select **Request relink** and confirm. Stripe sends a link to the associated customer for each selected account. The account details page shows relink status.

### Test and API scope

The guide names the `Tokenized Account Numbers`, `Reauthentication Required Immediately` and `Reauthentication Required Eventually` test institutions. In a sandbox, the customer email must match a confirmed user email on your Stripe account.

A separate hosted API preview can create relink sessions for higher volumes and return a URL for customized communication. The Accounts v2 preview enrollment callout concerns modeling customers as Accounts. It gives no authorization to use the hosted relink API preview.

## Related Pages

- [[stripe]]
- [[source-stripe-financial-connections-relink#November 2026 Financial Connections relink route selection]]
- [[source-stripe-api-financial-connections-accounts-object#June 2026 Dahlia upcoming Financial Connections deactivations]]
- [[source-stripe-api-financial-connections-sessions-create#March 2026 preview Financial Connections hosted relink]]
- [[source-stripe-accounts-v2-use-accounts-as-customers#Preview enrollment and limits]]

## Raw Sources

- [[raw/stripe-financial-connections-relink-hosted-2026-11-07|November 2026 capture]]
