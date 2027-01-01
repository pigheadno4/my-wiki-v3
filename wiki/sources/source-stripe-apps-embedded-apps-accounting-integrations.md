---
title: "Stripe — Embedded accounting software integrations for QuickBooks Online and Xero"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/embedded-apps/accounting-integrations"
raw_files:
  - "stripe-stripe-apps-embedded-apps-accounting-integrations-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 guide described how Connect platforms could embed third-party Stripe Apps for QuickBooks Online and Xero to automate accounting. It compared synchronization, account mapping, Connect support and billing, and invited readers to request access to the embedded components preview by email.

## Key takeaways and detail locators

- **QuickBooks Sync by Acodei** offered one-time authentication and guided setup. It synchronized sales, fees, payouts, refunds, invoices, customers, products and taxes per transaction in real time or in daily aggregates for large volumes. Users could map object types and multiple product types to QuickBooks Online accounts and verify synchronized objects in a real-time feed. (L24–40)
- **Xero** offered one-time authentication and one-button setup for a real-time bank feed. Its feature list named sales, fees, payouts and refunds, with a real-time payout feed for verification. The separate Connect description also mentioned customers, transactions and other relevant objects on the connected account without specifying that each appeared in the bank feed. (L62–77, L85)
- **Both integrations** supported off-Stripe payments such as checks, cash and payments through other processors using the Invoices paid out-of-band API. Platforms could supply additional data through Stripe metadata. (L35–37, L48, L75–76, L85)
- **Connect coverage** included Standard, Express, Custom and Unified Accounts with direct charges, destination charges and on-behalf-of flows for both apps. The guide scoped synchronization to relevant Stripe objects that existed on the connected account. (L42–48, L79–85)
- **Pricing at capture** included a free Acodei user tier and a free trial for paid tiers. Acodei offered direct self-service user billing or retroactive billing to the Connect platform based on user activity. The guide described Xero as free for all users. (L50–58, L87–89)
- **Preview access** required submitting an email to request access to embedded components for Apps. The guide showed a registration request without establishing approval. (L91–101)

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-embedded-apps-accounting-integrations-2026-11-07|stripe-apps/embedded-apps/accounting-integrations · 2026-11-07]]
