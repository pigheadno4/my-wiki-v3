---
title: "Stripe — App for Mirakl marketplaces"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/mirakl"
raw_files:
  - "stripe-use-stripe-apps-mirakl-2026-11-07.md"
tags: [stripe, mirakl]
---

## Overview

The November 7, 2026 guide described how Mirakl marketplace operators could set up Stripe Connect, test the Mirakl app and prepare for live payments. It covered B2C and B2B marketplaces, including multi-seller and hybrid orders (L7–L14, L18–L42).

## Key takeaways and detail locators

- The guide described Connect as compatible with all payment methods offered by Stripe. Automated payouts to external accounts depended on the operator’s configuration (L9–L14).
- Operators were to register for a Stripe account and implement the relevant payment methods through an existing app or a custom integration. They then activated Connect in the Dashboard, selected **Platform or marketplace** and configured Connect branding (L20–L26).
- Operators were to configure and install the Mirakl app in the test environment, adapt seller communications and payment requests using the linked onboarding and payment split workflows, then test onboarding, payments, refunds and payouts (L28–L34).
- After testing, operators were to activate their Stripe account, complete their Platform profile, then configure and install the app in the live environment before going live (L36–L42).
- The guide said workflows supported by the app required no manual intervention or operational supervision. If an operation failed, an alerting job emailed the operator. The guide did not describe automatic recovery (L44).

## Related

- [[stripe]]
- [[stripe-mirakl]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-mirakl-2026-11-07|use-stripe-apps/mirakl · 2026-11-07]]
