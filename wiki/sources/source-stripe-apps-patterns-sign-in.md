---
title: "Stripe — Sign-in template for Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/sign-in"
raw_files:
  - "stripe-stripe-apps-patterns-sign-in-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps guide required apps that ask users to sign in to use `SignInView` so users understand they’re connecting to Stripe. It also provided credential safety and onboarding guidance.

## Key takeaways and detail locators

- The guide listed creating an app as a prerequisite. The `SignInView` requirement applied when the app required sign-in (L9–13).
- To protect users’ passwords, the guide warned developers never to ask users to share their full set of credentials with Stripe (L17).
- Suggested practices included keeping content focused, avoiding links that could lead users away from onboarding, offering both sign-in and sign-up, and matching action labels to the app’s onboarding flow outside Stripe (L18–23).
- The JSX example imported `SignInView` from `@stripe/ui-extension-sdk/ui` and illustrated a primary sign-in action, a footer sign-up link and app branding (L26–48).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-sign-in-2026-11-07|stripe-apps/patterns/sign-in · 2026-11-07]]
