---
title: "Stripe — Design patterns for Stripe Apps"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-apps-ui]
canonical_url: "https://docs.stripe.com/stripe-apps/patterns"
raw_files:
  - "stripe-stripe-apps-patterns-2026-12-29.md"
  - "stripe-stripe-apps-patterns-2026-11-07.md"
---

## December 29, 2026 · Design patterns for Stripe Apps

Stripe Apps developers can offer sign-in from the app’s settings page when the app has neither a drawer nor a full-page view. For drawer and full-page apps, the guide points to `SignInView` for sign-in or sign-up.

- Use `OnboardingView` to guide users through required setup after installation. The guide identifies `SettingsView` as the root for the app’s settings page.
- Most patterns apply across Dashboard placements. Individual guides explain differences between drawers and full-page apps for layout, navigation, actions and status feedback.

On November 7, 2026, the overview directed developers of back-end-only apps to build onboarding in Stripe settings and recommended sign-in or sign-up as the first onboarding step (L20–22). On December 29, 2026, it describes settings sign-in by the absence of both drawer and full-page views and names `SignInView` for those two placements (L33–37). It adds a Dashboard placement guide (L11–20). The filter description retains `Chip` for table rows but drops the mention of `Select` for chart views (November 7 L16, December 29 L29). That omission does not establish removal of chart controls.

Evidence — [[raw/stripe-stripe-apps-patterns-2026-12-29|Design patterns for Stripe Apps, December 29]] · Where patterns apply L11–20, Layout L22–29, Onboarding L31–41, especially Settings sign in L37, User actions L43–48 and Status L50–58.

## Related

[[stripe]] · [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-2026-12-29|December 29, 2026 · Design patterns for Stripe Apps]]

- [[raw/stripe-stripe-apps-patterns-2026-11-07|Previous November 7 capture for comparison]]

