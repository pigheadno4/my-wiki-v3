---
title: "Stripe — Sign-in template for Stripe Apps"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/sign-in"
raw_files:
  - "stripe-stripe-apps-patterns-sign-in-2026-12-29.md"
  - "stripe-stripe-apps-patterns-sign-in-2026-11-07.md"
tags: [stripe, apps-ui]
---

## December 29, 2026 · Sign in template for Stripe Apps

Stripe Apps that require sign-in must use `SignInView`. In a full-page app, check the user’s sign-in state before rendering the router so every app URL requires sign-in.

- Create an app first. Never ask users to share their full set of credentials with Stripe.
- Until the user signs in, render `SignInView` inside `FullPageView` instead of the routes. Outside the drawer, it displays a compact description and actions without the drawer header.
- Stripe suggests keeping onboarding focused, offering sign-in and sign-up, and matching action labels to the app’s onboarding flow outside Stripe.

The November 7, 2026 guide ended with the basic JSX example (L26–48). The December 29, 2026 guide retained the sign-in requirement, credential warning, onboarding guidance and example (both captures L9–48) and added full-page routing instructions, display details and a JSX example (L50–81).

Evidence — [[raw/stripe-stripe-apps-patterns-sign-in-2026-12-29|Sign in template for Stripe Apps, December 29]] · December 29, 2026, “Sign in to a full-page app” L50–81, especially L52 for the rendering decision and L61–79 for the conditional router example.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-stripe-apps-patterns-sign-in-2026-12-29|December 29, 2026 · Sign in template for Stripe Apps]]

- [[raw/stripe-stripe-apps-patterns-sign-in-2026-11-07|stripe-apps/patterns/sign-in · 2026-11-07]]
