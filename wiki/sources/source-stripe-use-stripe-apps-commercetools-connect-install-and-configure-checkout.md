---
title: "Stripe — Install and configure the Stripe Payment app for Commercetools Checkout"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/commercetools-connect/install-and-configure-checkout"
raw_files:
  - "stripe-use-stripe-apps-commercetools-connect-install-and-configure-checkout-2026-12-29.md"
  - "stripe-use-stripe-apps-commercetools-connect-install-and-configure-checkout-2026-11-07.md"
tags: [stripe, app-integrations]
---

## December 29, 2026 · Install and configure the Stripe Payment app for Commercetools Checkout

Install Stripe Payment for Checkout from the Commercetools Connect marketplace to accept Stripe payments in the prebuilt Commercetools Checkout UI. The December guide updates the documented authentication and session URLs.

- Provide Stripe account details, identify the organization and project, and enable Commercetools Checkout. Select the installation region, organization and projects, supply the configuration variables, then enable the app under **Add Payments** with a display name and a 2–256 character key using alphanumeric characters, underscores or hyphens.
- Every Commercetools Composable Commerce API request requires an OAuth 2.0 token. Stripe recommends a restricted access key. Capture defaults to `automatic`. For `payment_intent.succeeded`, automatic capture calls for creating a Commercetools payment and adding `Charge:Success`, while manual capture adds `Charge:Success` to the existing payment.

On November 7, 2026, the documented defaults were `https://auth.europewest1.gcp.commercetools.com` and `https://session.europewest1.gcp.commercetools.com` (L42, L49). On December 29, 2026, both used `europe-west1` instead of `europewest1` (L42, L49). The OAuth requirement and session purpose stayed the same. The capture instructions for `payment_intent.succeeded` moved into one table row without changing either branch (November L76–L78, December L76).

Evidence — [[raw/stripe-use-stripe-apps-commercetools-connect-install-and-configure-checkout-2026-12-29|Install and configure the Stripe Payment app for Commercetools Checkout, December 29]] · Before you begin and Install the app L16–L33. Configure the Stripe Payment app L41–L55, especially `CTP_AUTH_URL` L42 and `CTP_SESSION_URL` L49. General settings L59–L61 and Webhooks L71–L76.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how merchants could install Stripe Payment for Checkout through the Commercetools Connect marketplace, configure Stripe payments in the prebuilt Commercetools Checkout UI, and map Stripe webhook events to Commercetools payment transactions.

## Key takeaways and detail locators

- Before installation, the merchant needed to provide Stripe account details, identify the Commercetools organization and project, and enable Commercetools Checkout in the composable commerce project. Installation took place directly in Commercetools (L16–L21).
- The installer selected **Stripe Payment for Checkout** in the Connect marketplace, chose the region, organization and projects, and supplied the configuration variables. Under **Add Payments**, the installer selected the app, entered a display name and a 2–256 character integration key using alphanumeric characters, underscores or hyphens, and enabled the integration (L25–L33).
- Commercetools configuration covered API, authentication and session URLs, the user account’s client ID and secret, JWT validation settings, the project key and access scope. Every composable commerce API call required an OAuth 2.0 token. `CTP_SCOPE` defined endpoint access and read and write permissions (L41–L49).
- Stripe recommended a restricted access key for `STRIPE_SECRET_KEY` in place of the default secret API key. Separate settings identified the webhook endpoint and supplied the Dashboard-created signing secret used by official libraries to verify webhook signatures (L53–L55).
- Capture defaulted to `automatic` and could be changed to `manual`. The connector also supported appearance settings for the Payment Element and Express Checkout Element. The enabler managed payment components, while the processor created the Stripe Payment Intent with metadata and converted webhook events into Commercetools transactions (L50–L52, L59–L61).
- For `charge.succeeded`, the guide specified creating a Commercetools payment if the payment had not been captured and adding `Authorization:Success` if the payment was made. For `charge.refunded`, it specified adding `Refund:Success` when `charge.captured` was true (L71–L72).
- For `payment_intent.succeeded`, automatic capture called for creating a Commercetools payment and adding `Charge:Success`. Manual capture called for adding `Charge:Success` to the payment. `payment_intent.canceled` called for adding `CancelAuthorization:Success` (L73, L76–L78).
- For `payment_intent.payment_failed` and `payment_intent.requires_action`, the guide documented only logging the event information in the connector app’s processor logs (L74–L75).

## Related

- [[stripe]]
- [[stripe-app-integrations]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-commercetools-connect-install-and-configure-checkout-2026-12-29|December 29, 2026 · Install and configure the Stripe Payment app for Commercetools Checkout]]

- [[raw/stripe-use-stripe-apps-commercetools-connect-install-and-configure-checkout-2026-11-07|use-stripe-apps/commercetools-connect/install-and-configure-checkout · 2026-11-07]]
