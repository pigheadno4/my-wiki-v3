---
title: "Stripe — Connect integration fundamentals"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-connect-accounts]
canonical_url: "https://docs.stripe.com/connect/integration-fundamentals"
raw_files:
  - "stripe-connect-integration-fundamentals-2026-12-29.md"
---

## December 29, 2026 · Connect integration fundamentals

Stripe Connect platforms can act for themselves or for connected accounts. API requests using platform credentials default to the platform, while a Connect event destination listens in the scope the platform selects.

- Make requests for the connected account to work with its payments or balances. The platform can also manage or support an individual connected account in the Dashboard.
- Direct charges on connected accounts trigger events in **Connected accounts**, while some Accounts v2 events for those same accounts use **Your account**. Verify webhook signatures before acting on events received through a webhook.
- If fee or negative balance settings conflict with the charge type, consult Stripe’s migration guide for a supported configuration. Platforms using Accounts v1 can use Accounts v2 with existing accounts when they need a v2 feature.
- In a sandbox, platforms can test account creation and verification, transfers to connected accounts and payouts to those accounts’ bank accounts.

Evidence — [[raw/stripe-connect-integration-fundamentals-2026-12-29|Connect integration fundamentals, December 29]] · December 29, 2026 capture, line 9 for platform roles, lines 11–17 for connected account settings and migration, lines 19–23 for API request context, event scope and webhook verification, and lines 25–27 for sandbox testing.

## Related

[[stripe]] · [[stripe-connect-accounts]]

## Raw Sources

- [[raw/stripe-connect-integration-fundamentals-2026-12-29|December 29, 2026 · Connect integration fundamentals]]

