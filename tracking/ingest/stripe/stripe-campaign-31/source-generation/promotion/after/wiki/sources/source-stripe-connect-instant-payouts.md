---
title: "November 2026 Connect Instant Payouts"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/instant-payouts"
raw_files:
  - "stripe-connect-instant-payouts-2026-11-07.md"
tags: [stripe, connect, payouts]
---

## November 2026 Connect Instant Payouts

This [[stripe|Stripe]] guide covers Instant Payouts for Connect platforms and their connected accounts. Completed card charges can fund an Instant Payout immediately. Bank debits such as ACH must settle first. Requests are available 24/7. The guide estimates typical settlement within 30 minutes and allows for bank delays.

### Account and destination eligibility

The platform needs an active daily-volume limit. This is shared across all connected accounts and resets at midnight US Central Time. Connected accounts need full terms of service and local payout currency. Even when the platform and account are in different regions, both must be in supported locations.

Check that a connected account has an eligible bank account or debit card. The separate external-account table lists supported destination types by location. It includes debit-card-only rows and a supported-bank-account-only row for HK. US prepaid debit cards are excluded. If the platform is responsible for connected accounts that might not cover negative balances, the guide directs it to enable debit card collection in Stripe-hosted interfaces. List external accounts and look for `instant` in each destination's `available_payout_methods`. Paginate past the default ten when needed. A request to an ineligible destination fails.

### Select the amount and collect fees

- With Application Fees, Stripe collects the application fee and initiates the payout synchronously. Retrieve the connected account’s Balance with `instant_available.net_available` expanded. Use the amount on the entry for the chosen destination as the maximum net of platform fees. Only eligible destinations appear, and the guide says expansion on the platform’s own balance errors. Using the gross amount instead can cause an Application Fee payout to fail.
- The alternate account-debit path uses the gross `instant_available.amount` for the payout and separately collects the fee through a subsequent Charge API debit. The guide lists same-region and consent conditions, additional cost, and reserves and currency requirements for creating a negative balance. Fee collection can be delayed after a full payout and separately reconciled.
- Create the payout with `method=instant` and the chosen external account as `destination`. The sample's 2% USD platform pricing and gross-to-net change are illustrative. The dated pricing section separately states Stripe charges the platform 1% and lists currency-dependent per-transaction minimum and maximum amounts. These bounds, the external destination table and account availability list answer different questions. Disclose platform-imposed fees to connected accounts.

### Initiate and manage risk

A platform can initiate manually from the connected account's Dashboard page when an Instant Available balance exists, following the connected account’s instructions and authorization. Use the API or the instant-payouts-promotion, balances or payouts embedded component with the Account Session `instant_payouts` feature for self-service. The capture distinguishes the demo from live use and limits its no-user-authentication production example to Custom accounts without Dashboard access.

Loss-liable platforms bear uncovered negative balances from refunds or disputes on instantly paid funds. The Dashboard eligibility controls are described as private preview. The guide supplies no account-specific limit or observed payout.

## Related Pages

- [[stripe-payouts#Instant Payouts]]
- [[source-stripe-payouts-instant#Related Pages]]

## Raw Sources

- [[raw/stripe-connect-instant-payouts-2026-11-07|Instant Payouts for Connect]]
