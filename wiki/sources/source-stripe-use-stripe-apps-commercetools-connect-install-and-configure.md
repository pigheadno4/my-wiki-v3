---
title: "Stripe — Install and configure the Commercetools Composable Commerce connector"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/commercetools-connect/install-and-configure"
raw_files:
  - "stripe-use-stripe-apps-commercetools-connect-install-and-configure-2026-11-07.md"
tags: [stripe, app-integrations]
---

## Overview

The November 7, 2026 guide described how to install Stripe Payment for Composable Commerce through Commercetools Merchant Center for a custom checkout, configure authentication and capture, and translate Stripe webhook events into Commercetools payment transactions.

## Key takeaways and detail locators

- The installer identified the Commercetools organization and project, selected Stripe Payment for Composable Commerce in the Connect Marketplace, chose the region, organization and projects, and supplied the configuration variables. In the Stripe Dashboard, the installer created a webhook with a test transaction URL and copied its signing secret. A post-deploy script replaced the URL upon successful authentication. L18–L26
- Every Commercetools Composable Commerce API call required an OAuth 2.0 token. Configuration included the Commercetools user account’s client ID and secret, project key, endpoint read and write scope, API and authentication URLs, JWT validation settings and a session URL for sharing information between the enabler and processor. L34–L42
- Stripe recommended a restricted access key for API authentication. The connector also took a webhook endpoint ID and a Dashboard-generated signing secret used with official libraries to verify webhook signatures. L46–L48
- The enabler managed embedded payment components. The processor created the Stripe Payment Intent with metadata and converted incoming webhooks into Commercetools transactions. Capture defaulted to automatic, with manual capture available. The Payment Element and Express Checkout Element each had configurable appearance settings. L43–L45, L50–L53, L65–L69
- Developers extending the GitHub codebase locally had to update `.env` in both the processor and enabler and assumed responsibility for deployment and configuration. L55–L63
- For `charge.succeeded`, the guide specified creating a Commercetools payment if the payment had not been captured and adding `Authorization:Success` if the payment was made. L78
- For `payment_intent.succeeded`, automatic capture created a Commercetools payment and added `Charge:Success`. Manual capture added `Charge:Success` to the payment. L82–L84
- `charge.refunded` added `Refund:Success` if `charge.captured` was true. `payment_intent.canceled` added `CancelAuthorization:Success`. For `payment_intent.payment_failed` and `payment_intent.requires_action`, the guide described only processor logging. L77, L79–L81
- The guide linked separately to the prebuilt Commercetools Checkout configuration and to subscription instructions. L9, L92

## Related

- [[stripe]]
- [[stripe-app-integrations]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-commercetools-connect-install-and-configure-2026-11-07|use-stripe-apps/commercetools-connect/install-and-configure · 2026-11-07]]
