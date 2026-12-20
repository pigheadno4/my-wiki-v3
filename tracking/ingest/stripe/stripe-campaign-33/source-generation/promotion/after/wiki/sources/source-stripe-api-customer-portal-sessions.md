---
title: "Stripe — Customer Portal Sessions API"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customer_portal/sessions"
raw_files:
  - "stripe-changelog-endive-2026-09-30-adds-session-recovery-for-expired-customer-portal-sessions-2026-11-07.md"
  - "stripe-api-customer-portal-sessions-2026-11-07.md"
tags: [stripe, billing, customer-portal, subscriptions, sessions, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] REST overview distinguishes a customer portal configuration, which defines features, from a customer-specific portal session, whose URL opens the Stripe-hosted subscription and billing management UI. The family lists `POST /v1/billing_portal/sessions` for creating a session (raw lines 5–11, 18–22).

## Session lifecycle and event

Create sessions on demand when customers intend to manage billing. The reference describes session URLs as short-lived and says an unvisited URL expires. It gives no exact duration or post-visit timeout. `billing_portal.session.created` means a portal session was created. It does not show that the customer visited the URL or made a subscription change (raw lines 13–16, 22).

- [[source-stripe-customer-management#November 2026 Customer Portal overview]] — The November product guide gives separate unused-session and most-recent-activity expiry windows.

### September 2026 preview Customer Portal Session recovery

The September 30, 2026 preview makes recovery opt-in for each Customer Portal Session. At creation set `after_expiration.type=customer_login`. After the original session expires, the customer can use its existing URL to verify their email address and obtain a replacement session with the same configuration. Optional `after_expiration.customer_login.expires_at` sets the recovery deadline. If omitted, Stripe says recovery can happen at any time after expiration. The returned Session includes the corresponding `after_expiration` property (September changelog raw lines 9–25).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.preview` (raw lines 71–78). The note leaves the original session duration, exact failure response at the recovery deadline, and whether or how a recovery email is sent unspecified.

See the separately indexed October Endive release in [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]]. The [[source-stripe-api-customer-portal-sessions-create#Versioned fixture and detail locators|November Create reference]] lists `after_expiration` as optional in prose. Its `2026-10-28.endive` test-mode fixture omits `after_expiration` and does not exercise recovery (November Create raw lines 16–47).

## Related

- [[stripe-subscriptions#Customer Portal]] — customer self-service and subscription status
- [[source-stripe-api-customer-portal-sessions-create]] — REST request and per-session settings
- [[source-stripe-api-customer-portal-configurations-object]] — portal configuration fields
- [[source-stripe-inapp-digital-goods-customer-portal]] — dated iOS app portal and return example
- [[source-stripe-checkout-subscriptions-quickstart]] — dated hosted subscription integration

## Raw Sources

- [[raw/stripe-changelog-endive-2026-09-30-adds-session-recovery-for-expired-customer-portal-sessions-2026-11-07|September 2026 preview Customer Portal Session recovery]]
- [[raw/stripe-api-customer-portal-sessions-2026-11-07|2026-11-07 Customer Portal Sessions API family reference]]
