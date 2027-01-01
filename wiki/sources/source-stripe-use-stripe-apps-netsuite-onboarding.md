---
title: "Stripe — Prepare for NetSuite connector onboarding"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/onboarding"
raw_files:
  - "stripe-use-stripe-apps-netsuite-onboarding-2026-11-07.md"
tags: [stripe, netsuite]
---

## Overview

The November 7, 2026 guide covered preparing Stripe and NetSuite accounts for Stripe Connector for NetSuite onboarding, including testing, user access, implementation partner permissions, and optional Billing and notification configuration.

## Key takeaways and detail locators

- The guide directed customers to install the app and set up their Stripe account if needed. (L9–L22)
- Stripe recommended testing in a NetSuite sandbox. Customers could configure the connector to sync Stripe test data to NetSuite production, but had to delete that data manually afterward. (L24–L26)
- Stripe recommended a dedicated NetSuite user to reduce disruption from account changes and make connector activity identifiable in the system log. A shared user was acceptable if no other integrations used it. Deleting that user could stop record syncing. (L28–L32)
- The implementation partner required temporary admin access for sandbox testing, live production implementation, and account-specific troubleshooting. For restricted access, Stripe recommended granting admin and GUI access in the sandbox and removing permissions before moving to production. The guide left the production access arrangements unspecified and referred customers to the partner for further instructions. (L34–L44)
- Customers using Stripe Billing with existing Stripe prices and NetSuite items needed two ID mapping sheets, one for customers across both systems and one for Stripe prices and NetSuite items. They also needed to determine the NetSuite revenue recognition rule and the record sync start date. (L46–L53)
- Customers could choose email recipients for payout reconciliation failures, credential issues, and connection updates in Stripe Dashboard under **Settings** → **Communication preferences** → **API alerts and actions**. The **Stripe Connector for NetSuite notifications** setting appeared only after connector installation and configuration. (L55–L59)

## Related

- [[stripe]]
- [[stripe-netsuite]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-onboarding-2026-11-07|use-stripe-apps/netsuite/onboarding · 2026-11-07]]
