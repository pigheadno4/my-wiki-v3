---
title: "Stripe Global Payouts Overview"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/global-payouts"
raw_files:
  - "stripe-global-payouts-2026-12-29.md"
  - "stripe-global-payouts-2026-11-07.md"
tags: [stripe, global-payouts, treasury, outbound-payments]
---

## December 29, 2026 · Global Payouts

Stripe Global Payouts lets businesses send money to third parties in more than 100 markets independently of payment acceptance. Stripe recommends it for businesses that already hold the licenses needed to move money themselves.

- Check for Treasury in the Dashboard and complete any required activation or additional information. Fund the financial account, create recipients through the API or let them enter their details in prebuilt forms, then send and track payouts.
- The guide lists GB and US as sender countries and 22 other countries for private-preview requests. Where Global Payouts is unavailable, Stripe suggests paying sellers abroad through Connect by making their connected accounts the merchants of record using direct charges or indirect charges with `on_behalf_of`.

The November 7, 2026 guide said more than 160 destination markets (lines 7 and 27). The December 29, 2026 guide says more than 100 (lines 7 and 27) and adds the Connect option for unsupported sender regions (line 37). The captures do not establish which destinations changed. Treasury setup and both sender lists stayed the same (November 7, lines 24–26 and 30–64, December 29, lines 24–26 and 30–64).

Evidence — [[raw/stripe-global-payouts-2026-12-29|Global Payouts, December 29]] · December 29, 2026, lines 7–9 and 20–28 for product fit and workflow, lines 30–68 for sender countries, Connect and private-preview requests.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe Global Payouts overview

The November 7 overview describes a payouts-only product decoupled from payment acceptance, aimed at businesses that already hold the licenses they need to move money. Its examples include payouts to customers, sellers, affiliates, contractors and other third parties. It lists more than 160 destination markets and describes local bank networks, Fedwire, SWIFT, debit cards and crypto wallets as rail categories. Use the separate recipient and rail guides for country-specific eligibility (raw lines 5–20).

### Setup and payout workflow

The guide requires Treasury. Check for Treasury in the Dashboard and complete any required activation or additional information. Fund the financial account, [[source-stripe-global-payouts-recipient-creation#November 2026 Global Payouts recipient creation|create recipients]] with the API or let them enter information through prebuilt forms, [[source-stripe-global-payouts-send-money#November 2026 sending Stripe Global Payouts|send payouts]], then [[source-stripe-global-payouts-manage-payouts#November 2026 managing Stripe Global Payouts|monitor status or download reports]] (raw lines 22–28).

### Sender countries and private preview

The captured sender availability lists **GB and US**. The separate private-preview sender access list is **AT, AU, BE, BG, CY, DE, EE, ES, FI, FR, GR, HR, IE, IT, LT, LU, LV, MT, NL, PT, SI and SK**. Those businesses can request access. This dated sender list has a different scope from the destination market count, and the request form gives no indication of enrollment or approval for an individual business (raw lines 30–76).

## Related Pages

- [[stripe]]
- [[stripe-treasury-money-movement#Related routes]]
- [[source-stripe-connect-cross-border-payouts-to-recipients-compare-global-payouts#November 2026 Connect cross-border and Global Payouts comparison]]
- [[stripe-index#Money Management Outbound Payments API (v2)]]
- [[source-stripe-global-payouts-payout-methods#November 2026 sender rails and capabilities]]
- [[source-stripe-global-payouts-recipient-countries#November 2026 recipient countries and currencies]]

## Raw Sources

- [[raw/stripe-global-payouts-2026-12-29|December 29, 2026 · Global Payouts]]

- [[raw/stripe-global-payouts-2026-11-07|November 2026 Global Payouts product overview]]
