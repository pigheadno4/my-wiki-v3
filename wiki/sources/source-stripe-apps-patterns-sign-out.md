---
title: "Stripe — Sign out for Stripe Apps"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/sign-out"
raw_files:
  - "stripe-stripe-apps-patterns-sign-out-2026-12-29.md"
  - "stripe-stripe-apps-patterns-sign-out-2026-11-07.md"
tags: [stripe, apps-ui]
---

## December 29, 2026 · Sign out for Stripe Apps

Give users a way to sign out of your Stripe App. Stripe recommends different link placements for drawer views and full-page apps.

- Create an app before applying the design guidance.
- In drawer views, place a sign-out link below the content on every page.
- In full-page apps, place a link on the app settings page and another in the full-page view. Users without app settings access cannot see the settings button in the `FullPageView` header.

On November 7, 2026, Stripe suggested placing a sign-out link below the content on every page without specifying a view type (L15–18). On December 29, 2026, Stripe scoped that suggestion to drawer views and added two recommended placements for full-page apps to account for restricted settings access (L15–20). Both captures retain the sign-out instruction and app creation prerequisite (L9–13 in both).

Evidence — [[raw/stripe-stripe-apps-patterns-sign-out-2026-12-29|Sign out for Stripe Apps, December 29]] · Before you begin (L11–13) and Suggested use (L15–20), especially the full-page settings access exception at L20.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Stripe Apps design guide instructed developers to give users a way to sign out of their app.

## Key takeaways and detail locators

- The guide listed creating an app as a prerequisite (L11–13).
- It suggested placing a sign-out link below the content on every page and illustrated that placement. The specific placement was a recommendation (L15–18).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-sign-out-2026-12-29|December 29, 2026 · Sign out for Stripe Apps]]

- [[raw/stripe-stripe-apps-patterns-sign-out-2026-11-07|stripe-apps/patterns/sign-out · 2026-11-07]]
