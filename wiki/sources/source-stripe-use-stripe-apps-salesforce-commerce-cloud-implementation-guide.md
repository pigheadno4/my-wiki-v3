---
title: "Stripe — Salesforce B2C Commerce implementation guide"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/salesforce-commerce-cloud/implementation-guide"
raw_files:
  - "stripe-use-stripe-apps-salesforce-commerce-cloud-implementation-guide-2026-11-07.md"
tags: [stripe, salesforce-commerce]
---

## Overview

The November 7, 2026 snapshot described how to install and configure the Stripe LINK cartridge for Salesforce B2C Commerce storefronts, connect the Salesforce Commerce app to a Stripe account, and adapt checkout using SFRA 4.4 examples.

## Key takeaways and detail locators

- The guide required choosing either the controller or SFRA model. It directed implementers to import all three cartridges into UX Studio and associate them with a server connection. For SFRA, each participating storefront needed `app_stripe_sfra:int_stripe_sfra:int_stripe_core` in its cartridge path. Business Manager needed `int_stripe_core`. The guide also covered importing site-specific metadata and compiling storefront styles. L9–L48
- `STRIPE_CREDIT` handled cards only and was assigned to `CREDIT_CARD`. Business Manager’s Credit/Debit Cards list limited which cards the storefront accepted. `STRIPE_APM` handled payment methods through Payment Element and Express Checkout Element. The guide directed implementers to enable `STRIPE_APM_METHODS` for dynamic payment methods or the Payment Request Button. L50–L68, L189
- The Payment Request Button was deprecated and unsupported in Stripe.js `endive` or later. Maintaining an existing integration required enabling `STRIPE_PAYMENT_REQUEST_BTN` and using `https://js.stripe.com/dahlia/stripe.js` instead of the documented `endive` URL. The guide recommended migrating to Express Checkout Element. L70, L97
- The installer selected the Stripe account, reviewed and approved app permissions, chose a testing environment or live mode, and stored the generated keys securely. Manual site configuration called for the app’s secret and publishable API keys. Business Manager’s alternative Quick Setup asked for the app’s publishable key and restricted access key for the selected sites. L72–L91, L112–L120
- Capture was enabled by default. Setting **Capture Funds on a Stripe charge** to `false` selected authorization instead. Salesforce B2C Commerce used the Dashboard webhook signing secret to validate signed message contents. The guide called for configuring allowed webhook statuses without specifying their values in the text. L93–L110
- Apple Pay setup included handling the domain association path in `RedirectURL.js`, temporarily assigning a sandbox site alias with an enabled locale, hosting the association file and verifying the domain in the Dashboard. The guide called for configuring the Apple verification string in the sandbox when using the Payment Request Button. L101, L122–L185
- The SFRA 4.4 examples required controller changes only for replaced endpoints. Implementers who had already replaced an endpoint were to merge the cartridge changes into their controller. Untouched endpoints needed no changes. The examples covered checkout validation, order creation and placement, wallet payment instrument deletion using the `UUID` query parameter, and Apple Pay redirects. L191–L241, L299–L349
- The order placement example showed only the non-APM branch. For a Stripe payment instrument with the PaymentIntent review flag set, it returned an order confirmation URL before the fraud check. A failed fraud check called `OrderMgr.failOrder`. The example did not establish payment completion or show how APM orders were placed. L241–L297
- Enabling `STRIPE_PAYMENT_ELEMENT` could replace other checkout methods. Saving methods for future purchases required enabling the separate save preference. Displaying saved cards in the credit card tab required enabling `CREDIT_CARD` alongside `STRIPE_PAYMENT_ELEMENT`. L378–L384
- The optional Radar insights display in Business Manager’s Orders section required setting **Risk Score Data** to `Yes`. L386–L391

## Related

- [[stripe]]
- [[stripe-salesforce-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-salesforce-commerce-cloud-implementation-guide-2026-11-07|use-stripe-apps/salesforce-commerce-cloud/implementation-guide · 2026-11-07]]
