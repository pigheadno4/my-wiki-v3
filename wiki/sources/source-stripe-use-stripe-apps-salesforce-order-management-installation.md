---
title: "Stripe — Install the Stripe app for Salesforce Order Management"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/salesforce-order-management/installation"
raw_files:
  - "stripe-use-stripe-apps-salesforce-order-management-installation-2026-11-07.md"
tags: [stripe, salesforce-commerce]
---

## Overview

The November 7, 2026 installation guide described how to connect a Salesforce Order Management org to a Stripe account, configure payment gateways and webhooks, and modify order flows for captures and refunds. The integration supported a single B2C storefront and one-time manual capture only, excluding over-capture and multi-capture (L9–L16, L105–L150).

## Key takeaways and detail locators

- Before installation, the guide directed users to identify the Salesforce org and B2C Commerce store and review the linked entitlements and prerequisites. It specified **Install for Admins Only**, approval of access to and from third-party websites, and verification under **Installed Packages** (L11–L12, L20–L30).
- The recommended synchronous provider used the `StripeAdapter` Apex class and `StripeProvider` developer name. The asynchronous provider used `StripeAsyncAdapter` for both. Both payloads set `IdempotencySupported` to `No`. The guide linked to Salesforce’s setup procedures and allowed skipping asynchronous steps 2 and 3 if already completed for the synchronous adapter (L36–L75).
- Both gateway configurations recommended an active `SALESFORCE_PAYMENTS` record with the `StripeAPI` named credential ID and the corresponding provider ID. For asynchronous setup, the guide instructed users to insert a first gateway record or update the one created during synchronous setup (L50–L59, L75–L84).
- The asynchronous webhook example used a publicly accessible HTTPS URL, the Salesforce org’s API version of 49.0 or later, and the asynchronous provider ID in the `provider` query parameter. The guide directed users to register `charge.refunded`, `charge.succeeded`, and `charge.captured` in Stripe Workbench, create the destination, and save the signing secret (L86–L103).
- In **Stripe OM Setup**, authorization granted Salesforce access to Stripe data for captures and refunds. The guide recommended leaving live mode disabled for testing and reauthorizing when moving to live mode for real transactions. Returning from live to test mode did not require reauthorization. After authorization, users were to store the asynchronous webhook signing secret, confirm the update, and finish setup (L109–L134).
- The guide described a custom OAuth integration packaged with the app because Salesforce did not support Stripe as an OAuth provider. It directed users to modify the relevant payment or refund flow and save a new flow version. The general instruction placed the token action immediately before **Ensure Funds**, while the capture example placed it before **Capture Funds** (L136–L147).
- The guide described completing captures and refunds for payment methods associated with Salesforce commerce payments on orders placed through B2C Commerce Cloud. Operations and testing appeared only as next-step links (L150–L155).

> [!warning] Contradiction
> The asynchronous gateway table referred to the synchronous provider and `StripeProvider`, but its query selected `StripeAsyncAdapter` and included a final period absent from the later query. The example webhook URL contained a literal `%20` before `?provider` (L83–L89). The OAuth description named `getAccesToken`, while the flow instructions used `getAccessToken` and named different actions for token placement (L138–L147). The guide did not reconcile these differences.

## Related

- [[stripe]]
- [[stripe-salesforce-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-salesforce-order-management-installation-2026-11-07|use-stripe-apps/salesforce-order-management/installation · 2026-11-07]]
