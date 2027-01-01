---
title: "Stripe — Getting started with Sources in the iOS SDK (deprecated)"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/mobile/ios/sources"
raw_files:
  - "stripe-mobile-ios-sources-2026-11-07.md"
tags: [stripe, ios-sdk]
---

## Overview

The November 7, 2026 guide documents the deprecated iOS Sources integration. Stripe plans to remove support, requires existing integrations to migrate to the Payment Intents and Payment Methods APIs, and excludes new integrations. The guide explains how to create an `STPSource`, determine whether customer action is required, and coordinate backend charging through webhooks when it is.

## Key takeaways and detail locators

- **Deprecated (L14–22).** The guide assumes an installed and configured Stripe iOS SDK and familiarity with Sources. Strong Customer Authentication requirements might apply depending on the region.
- **Create an STPSource object (L40–46).** Use the payment-method-specific helper constructors to assemble `STPSourceParams` from the collected payment details. Pass the parameters to `STPAPIClient`’s `createSourceWithParams:` method.
- **Check if further action is required from your customer (L48–68).** Inspect the new source’s `flow`. For `STPSourceFlowNone`, no further customer action is required. The Swift example checks both `.none` and `.chargeable` before asking the backend to create a charge using the source ID.
- **Check if further action is required from your customer (L70–78).** `STPSourceFlowRedirect` requires confirmation on the payment method’s website or app. `STPSourceFlowReceiver` requires the customer to send funds to the account specified in the source. `STPSourceFlowVerification` requires an ownership code that the integration posts to the Stripe API.
- **Check if further action is required from your customer (L78).** When customer action is required, the iOS app should not initiate the backend charge request. The backend should listen for `source.chargeable` and charge the source even if the customer never returns to the app. The app should display confirmation based on source status (L34–38).
- **Redirect your customer to authorize a source (L82–119).** Specify a return URL when creating a redirect source, using a custom URL scheme or universal link supported by the app. Stripe recommends `STPRedirectContext` to open `redirect.url`. Using it requires configuring the app delegate to forward URLs to the Stripe SDK.
- **Redirect your customer to authorize a source (L121).** The `STPRedirectContext` completion block runs after the customer returns to the app. Authorization may still be incomplete. Server-side webhooks can report changes in the source’s chargeable state.

## Related

- [[stripe]]
- [[stripe-ios-sdk]]

## Raw Sources

- [[raw/stripe-mobile-ios-sources-2026-11-07|mobile/ios/sources · 2026-11-07]]
