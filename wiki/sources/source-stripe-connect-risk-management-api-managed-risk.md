---
title: "API-based Managed Risk for Connect"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/risk-management/api-managed-risk"
raw_files:
  - "stripe-connect-risk-management-api-managed-risk-2026-11-07.md"
tags: [stripe, connect, managed-risk, preview, webhooks]
---

## November 2026 API integration for Connect Managed Risk

The November 7, 2026 [[stripe|Stripe]] preview guide describes offering Managed Risk through a platform’s own website interface without providing embedded or hosted onboarding or Dashboard access. Stripe takes the financial risk of unrecoverable negative balances. The platform controls email, notifications, onboarding and authentication. The capture describes the API-based model and its preview entry point. [Raw lines 5–14](../../raw/stripe-connect-risk-management-api-managed-risk-2026-11-07.md#L5-L14) and [32–44.](../../raw/stripe-connect-risk-management-api-managed-risk-2026-11-07.md#L32-L44)

### Merchant support and interventions

The platform supports connected accounts with payments, payouts and risk issues. Stripe says it will not email the platform’s users in this model. The platform receives Stripe webhooks and alerts its users to the actions needed to resolve a risk intervention. For embedded intervention workflows, see [[source-stripe-connect-embedded-risk#Authenticated response and support|the separate embedded guide]]. This API preview capture gives no event names or payload contract. [Raw lines 16–21.](../../raw/stripe-connect-risk-management-api-managed-risk-2026-11-07.md#L16-L21)

### Authentication, credentials and preview access

Internally or externally managed authentication must meet or exceed Stripe’s minimum requirements. The guide also requires a history of very low account takeover rates, access policies limiting Stripe API calls to known platform servers, and restricted-access API keys. It provides no quantitative authentication or account-takeover benchmark. The email registration example submits a request to join the preview. It provides no admission or production-access result. [Raw lines 23–44.](../../raw/stripe-connect-risk-management-api-managed-risk-2026-11-07.md#L23-L44)

## Related Pages

- [[source-stripe-connect-embedded-risk#Authenticated response and support|Embedded Managed Risk response and support]]
- [[source-stripe-connect-design-an-integration#Charges, payouts and managed risk|Connect integration design and risk choices]]
- [[source-stripe-connect-risk-management#November 2026 Connect risk management options|Connect negative-balance responsibility]]

## Raw Sources

- [[raw/stripe-connect-risk-management-api-managed-risk-2026-11-07|November 7, 2026 API-based Managed Risk preview capture]]
