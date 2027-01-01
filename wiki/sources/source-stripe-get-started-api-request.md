---
title: "Stripe First API Request and Key Scope"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/api-request"
raw_files:
  - "stripe-get-started-api-request-2026-11-07.md"
tags: [stripe, api, api-keys, workbench, sandbox]
---

## November 2026 Stripe first API request and key scope

Stripe provides publishable and secret keys for sandbox and live environments. Complete account setup before moving real money with live keys. The November 7 tutorial uses Stripe Shell to run a CLI Customer-create example inside the documentation sandbox. Its optional explicit-key example uses a sandbox secret key. Both example Customer responses give `livemode: false`. For the separate local CLI setup, see [[source-stripe-api-authentication#CLI and SDKs]] (raw lines 9–17, 19–110).

In the tutorial, the request's key determines the environment where its Customer and event evidence is visible. In sandbox Workbench, look for the customer creation request under **Logs** and the Customer creation event under **Events**. The examples establish two separate views for this operation (raw lines 112–124).

### API keys and webhook secrets

The guide introduces the server-side example using a secret key. Its key table describes the scope of each credential (raw lines 126–137).

| Credential | Scope |
| --- | --- |
| Publishable `pk_…` | Safe to distribute in supported frontend integrations such as Stripe.js, Elements and mobile SDKs. Permits supported token and PaymentMethod creation, without access to operations such as creating charges or reading account data. |
| Restricted `rk_…` | Private API key with permissions chosen for the workload. The guide recommends restricted keys for new use cases and migration from unrestricted secret keys where suitable. |
| Secret `sk_…` | Private server key with broad, unrestricted API permissions in its environment. |
| Organization `sk_org_…` | Private API key scoped at organization level for working across Stripe accounts. Use the dedicated organization-key reference for its request contract. |
| Managed | Certain hosting platforms deliver these secret API keys directly to hosted applications, issue them and rotate them. |

Each webhook endpoint has a separate signing secret. The receiver uses it to verify Stripe as the sender. API credentials and webhook signing secrets serve different purposes (raw lines 139–143).

## Related Pages

- [[stripe]]
- [[source-stripe-api-tour#Related Pages]]
- [[source-stripe-api-authentication#API keys and workload identity]]
- [[source-stripe-api-authentication#CLI and SDKs]]
- [[source-stripe-api-customers-create#Overview]]

## Raw Sources

- [[raw/stripe-get-started-api-request-2026-11-07|November 2026 first Stripe API request guide]]
