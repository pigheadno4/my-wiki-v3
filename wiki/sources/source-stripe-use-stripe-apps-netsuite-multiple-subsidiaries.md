---
title: "Stripe — Multiple NetSuite subsidiaries"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/multiple-subsidiaries"
raw_files:
  - "stripe-use-stripe-apps-netsuite-multiple-subsidiaries-2026-11-07.md"
tags: [stripe, netsuite]
---

## Overview

The November 7, 2026 guide described how the Stripe Connector for NetSuite mapped Stripe accounts to subsidiaries, handled currency conversion and bank reconciliation, and selected accounts across payment workflows. The default was one Stripe account per subsidiary. Businesses transacting on each of multiple subsidiaries needed a separate account for each one. (L7–L16, L30, L51–L54)

## Key takeaways and detail locators

- Stripe recommended associating each account with a different NetSuite subsidiary. The connector also supported syncing multiple accounts to one subsidiary, but a single account could not serve multiple subsidiaries. One account could have one or more settlement currencies. (L11–L20, L30)
- Stripe reported all transactions in an account to the relevant government authority as belonging to a single entity, even if they spanned subsidiaries. Businesses could not split one account’s transactions across legal entities. The guide advised consulting an implementation partner about accounting and technical implications and legal counsel about the business’s circumstances. It did not provide official legal or tax advice. (L20–L26)
- For separate configurations, businesses could use multiple accounts to restrict access to Stripe data. Each account had its own connector configuration. Customer support and finance teams would not have access to multiple accounts. Businesses had to deposit revenue into different bank accounts according to the site or app where the purchase occurred. (L32–L38)
- Multiple accounts might be unnecessary when configurations were similar, data access needed no restrictions, sites or application components needed separate API keys, or sites and apps needed to share saved payment methods. (L40–L47)
- Businesses using multiple accounts could implement logic to switch accounts across systems. They had to update both the invoice payment page and the customer payment page to specify which account to use, along with their e-commerce application if applicable. (L49–L54)
- The connector supported testing multiple accounts with multiple subsidiaries. The guide directed businesses to their implementation partner to get started. (L56–L58)

## Related

- [[stripe]]
- [[stripe-netsuite]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-multiple-subsidiaries-2026-11-07|use-stripe-apps/netsuite/multiple-subsidiaries · 2026-11-07]]
