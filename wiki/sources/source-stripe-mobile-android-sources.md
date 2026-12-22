---
title: "Stripe — Getting started with Sources in the Android SDK (deprecated)"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/mobile/android/sources"
raw_files:
  - "stripe-mobile-android-sources-2026-11-07.md"
tags: [stripe, android-sdk]
---

## Overview

The November 7, 2026 guide documents the legacy Android Sources payment flow. Stripe plans to remove Sources API support. Existing integrations must migrate to the Payment Intents and Payment Methods APIs, and new integrations can’t use Sources. The guide explains Android threading requirements, customer authorization, browser return handling and backend charge creation.

## Key takeaways and detail locators

- **Prerequisites and migration** — `#### Deprecated` and the introductory paragraphs that follow assume an installed and configured Android SDK and familiarity with Sources. Strong Customer Authentication requirements may apply depending on the region. The guide specifies neither an SDK version nor a removal date.
- **Payment flow** — Under `# [Deprecated] Getting started with Sources in the Android SDK`, create a Source representing the customer’s payment method and check whether the customer must act. If no action is required, confirm the source is ready before creating a charge on the backend. Otherwise, present authorization instructions, listen for Stripe webhooks on the backend to create the charge and display confirmation in the app based on the source’s status.
- **Creation and threading** — `## Create a Source object` lists type-specific `SourceParams` factories. Each payment type requires its own inputs. Call asynchronous `createSource` on the UI thread. Run blocking `createSourceSynchronous` on a separate thread because calling it on the UI thread crashes the app.
- **Redirects and 3D Secure** — `## Check if further action is required from your customer` illustrates checking `getFlow()` for `Source.REDIRECT` and retrieving the authorization URL. Redirect-based sources require a return URL at creation. Use a consistent URL unique to the app because sharing it across apps can open the wrong one. Stripe recommends Payment Intents for cards verified with 3D Secure.
- **Activity re-entry** — `## Redirect your customer to authorize a source` directs the app to open the external authorization URL. Declare an `intent-filter` in `AndroidManifest.xml` for the activity that creates redirect-based sources and set `android:launchMode="singleTask"` to prevent a duplicate activity when the customer returns.
- **Status after return** — In `## Redirect your customer to authorize a source`, the Java `onNewIntent` example compares the returned source ID and client secret with the original source to identify the redirect. It recommends polling the app’s backend for status updates based on source webhooks. The redirect match alone does not establish payment success.

## Related

- [[stripe]]
- [[stripe-android-sdk]]

## Raw Sources

- [[raw/stripe-mobile-android-sources-2026-11-07|mobile/android/sources · 2026-11-07]]
