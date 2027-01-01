---
title: "Stripe — Install and configure the Commercetools Composable Commerce connector"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/commercetools-connect/install-and-configure"
raw_files:
  - "stripe-use-stripe-apps-commercetools-connect-install-and-configure-2026-12-29.md"
  - "stripe-use-stripe-apps-commercetools-connect-install-and-configure-2026-11-07.md"
tags: [stripe, app-integrations]
---

## December 29, 2026 · Install the app for Composable Commerce from your merchant center

Install Stripe Payment for Composable Commerce from Commercetools Merchant Center to build a custom checkout. The December guide gives revised default URLs for OAuth authentication and session creation.

- Select the region, organization and projects, then supply the connector settings. Create a Stripe Dashboard webhook with a test transaction URL and copy the signing secret. A post-deploy script updates the URL after successful authentication.
- Every Composable Commerce API request requires an OAuth 2.0 token. Stripe recommends a restricted API key. Capture defaults to automatic, with manual capture available.

On November 7, 2026, the documented defaults for `CTP_AUTH_URL` and `CTP_SESSION_URL` used `europewest1` (L35, L42). On December 29, 2026, both use `europe-west1` (L35, L42). The API default already used `europe-west1` in both captures (L34). The `payment_intent.succeeded` capture rules are unchanged despite the table reformatting (November L82–L84, December L82).

Evidence — [[raw/stripe-use-stripe-apps-commercetools-connect-install-and-configure-2026-12-29|Install the app for Composable Commerce from your merchant center, December 29]] · Install the app L23–L26, Configure the app L34–L48, Webhooks L77–L82

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-use-stripe-apps-commercetools-connect-install-and-configure-2026-12-29|December 29, 2026 · Install the app for Composable Commerce from your merchant center]]

- [[raw/stripe-use-stripe-apps-commercetools-connect-install-and-configure-2026-11-07|use-stripe-apps/commercetools-connect/install-and-configure · 2026-11-07]]
