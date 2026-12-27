---
title: "Stripe — API authentication methods for Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/api-authentication"
raw_files:
  - "stripe-stripe-apps-api-authentication-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 Stripe Apps guide compared three ways to authenticate Stripe API requests on behalf of users. It identified the platform key as the default and described how to select a method in the app manifest.

## Key takeaways and detail locators

- **Platform key.** The app developer’s account secret API key made requests on behalf of the user’s account. The guide suggested this method for managing fewer keys per installation or distributing an app through Embedded Stripe Apps, which it marked as a private preview (lines 13–14).
- **OAuth 2.0.** The guide directed developers to initialize the Stripe SDK with the access token for the account they represented. It suggested OAuth for software that already used OAuth elsewhere or let users manage the integration themselves (lines 15–16).
- **Restricted API key.** Stripe generated a permissioned key at installation. Users needed to copy and paste it into the developer’s software. Suggested uses included on-premises software and systems that could not support platform or OAuth onboarding (lines 17–18).
- **Configuration.** The manifest field `stripe_api_access_type` took one of `platform`, `oauth`, or `restricted_api_key`. The guide linked to separate setup instructions for each method (lines 20–32, 35–38).

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-api-authentication-2026-11-07|stripe-apps/api-authentication · 2026-11-07]]
