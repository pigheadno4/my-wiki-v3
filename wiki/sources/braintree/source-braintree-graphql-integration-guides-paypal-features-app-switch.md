---
title: "Braintree GraphQL PayPal App Switch"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/graphql/integration_guides/paypal/features/app-switch"
raw_files:
  - "braintree/graphql/integration_guides/paypal/features/app-switch-2026-12-26.md"
tags: [braintree, paypal-braintree-integration]
---

## Overview

The December 26, 2026 standalone GraphQL guide covers Pay Now App Switch for one-time checkout, saved payments and saving with purchase. Merchants opt in with `appSwitchContext`. Native apps should check PayPal installation and Android link handling and register verified deep links. US merchants using mobile web fall back to web approval. Avoid tablets, desktops, web views, iframes and embedded browser tabs (lines 17–38, 74–130, 184–230).

Read app return fragments client-side and verify approval before vaulting or charging. Handle web fallback for either return mode on the client or server (lines 544–687).

The schema may change. Mobile web requires matching checkout URLs despite the purchase-and-save example. Status query names differ between prose and GraphQL examples (lines 176–181, 271–280, 389–395, 411–488, 680–685).

> [!info] App Switch depends on the integration
> The standalone GraphQL guide describes a mobile web handoff to the PayPal app. The Braintree JavaScript v3 SDK guide excludes web SDK integrations. Check which interface starts checkout before applying either instruction. See [[source-braintree-docs-guides-paypal-features-app-switch-javascript-v3]].

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/graphql/integration_guides/paypal/features/app-switch-2026-12-26|December 26, 2026 website snapshot]]
