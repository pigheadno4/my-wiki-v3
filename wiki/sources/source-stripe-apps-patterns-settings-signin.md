---
title: "Stripe — Settings page sign-in for Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/settings-signin"
raw_files:
  - "stripe-stripe-apps-patterns-settings-signin-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 guide described a settings page sign-in pattern for onboarding users of Connect extensions and back-end-only apps.

## Key takeaways and detail locators

- The guide assumed an existing app and recommended following the same onboarding pattern used in a drawer. It advised omitting unnecessary context and using `FocusView` when users needed additional information (L11–21).
- The JSX example rendered `SettingsView` for signed-in users and `SignInView` otherwise. The app supplied the sign-in state. The example showed conditional rendering and illustrative sign-in and sign-up links without implementing authentication (L26–53).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-settings-signin-2026-11-07|stripe-apps/patterns/settings-signin · 2026-11-07]]
