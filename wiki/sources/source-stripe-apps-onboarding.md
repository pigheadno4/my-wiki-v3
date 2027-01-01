---
title: "Stripe — App onboarding in the Dashboard"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/onboarding"
raw_files:
  - "stripe-stripe-apps-onboarding-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 guide described how Stripe Apps could present sign-in and initial setup across Dashboard entry points and when apps could use Stripe authentication to skip user-facing onboarding.

## Key takeaways and detail locators

- The guide recommended `OnboardingView` and, when sign-in was needed, `SignInView`. Each page-specific view and the Dashboard default view should check onboarding completion on first load and show a launch button if setup was incomplete. Apps without a default view were instructed to create one. (L19–24)
- A default view used only for onboarding could return `null` after completion. The Dashboard would then show its default drawer to direct users to a page-specific view. (L24)
- Apps with a full-page view needed the same check on its landing route. The `onboarding` route descriptor opened a modal over that view. The full-page view had to render content because it had no drawer fallback. Without a post-install action, the Dashboard sent users directly to the full-page view after installation, so they might never open the default view. (L25)
- Zero-touch onboarding applied to apps that stored data in an external back end and needed no separate user accounts. The back end first had to authenticate requests from the app’s UI. It could then associate stored data with a Stripe-provided user ID or account ID. Users already signed into the Dashboard needed no additional sign-in and could use the app immediately after installation. (L29–31)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-onboarding-2026-11-07|stripe-apps/onboarding · 2026-11-07]]
