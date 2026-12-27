---
title: "Stripe — Install and configure the Stripe Connector Add-ons bundle for NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/stripe-connector-add-ons"
raw_files:
  - "stripe-use-stripe-apps-netsuite-stripe-connector-add-ons-2026-11-07.md"
tags: [stripe, netsuite]
---

## Overview

The November 7, 2026 guide documented how to install the Stripe Connector Add-ons bundle in NetSuite and configure each participating Stripe account. The bundle was a prerequisite for NetSuite Auto Pay, Payment Linker, Paid Out-of-Band and NetSuite-Initiated Refunds. Existing SuiteSync users were directed to separate [migration instructions](https://docs.stripe.com/use-stripe-apps/netsuite/migration/stripe-connector-add-ons.md). L13–L20

## Key takeaways and detail locators

- Install bundle `502910` through NetSuite SuiteBundler in the intended NetSuite sandbox or production account. Leave bundle components unchanged during installation. L26–L32, L38
- Create a `Stripe Account` custom record for each Stripe account using the bundle. Copy the account ID from the intended Stripe environment. A general Stripe sandbox had its own ID, while the legacy test mode sandbox shared the live account ID. Mark the sole record as the default or choose one default if configuring multiple records. L34–L54
- Save the record and copy the full `TEST KEY API SECRET ID` for either Stripe sandbox type or `LIVE KEY API SECRET ID` for live mode into the new NetSuite API secret’s `ID` field. L56–L64
- In the matching Stripe Dashboard account, create a restricted key for another website using the correct NetSuite sandbox or production account’s base URL. Paste the `rk_test_` or `rk_live_` key into both NetSuite password fields. Select **ALLOW FOR ALL SCRIPTS** and **ALLOW FOR ALL DOMAINS** on the secret’s **Restrictions** tab. Changing or adding NetSuite users as owners was optional. Save and confirm the secret appears in the list. L66–L78
- Run **Validate API Keys** and check that `TEST KEY STATUS` for a sandbox or `LIVE KEY STATUS` for live mode moves from `Pending` to `Ready`. For `Not Ready`, check that the Stripe account ID and key came from the same environment. `Ready` completed only that account’s custom record setup. Repeat for other participating accounts and install the applicable workflows separately. L80–L88, L94–L101

## Related

- [[stripe]]
- [[stripe-netsuite]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-stripe-connector-add-ons-2026-11-07|use-stripe-apps/netsuite/stripe-connector-add-ons · 2026-11-07]]
