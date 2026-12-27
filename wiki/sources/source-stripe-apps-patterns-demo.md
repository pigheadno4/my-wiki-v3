---
title: "Stripe — Demo content for Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/demo"
raw_files:
  - "stripe-stripe-apps-patterns-demo-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 guide recommended keeping Stripe Apps demos brief and focused on the app’s main functionality. It illustrated how to offer a demo during onboarding through a `SignInView` description action.

## Key takeaways and detail locators

- The guide listed creating an app as a prerequisite and suggested a dedicated demo page view that would leave the onboarding flow uninterrupted (L9–18).
- The JSX example kept “Sign in” as the primary action and used `descriptionActionLabel`, `descriptionActionTitle` and `descriptionActionContents` to present a “View demo” action titled “Todo lists” with a “Create list” button (L23–46).
- A caution banner identified the content as a demo. Its statement about data becoming visible after sign-in was illustrative copy and did not establish actual data visibility. The sample omitted the remaining demo content and used `Link` and `Box` without showing their imports (L26–27, L35, L42, L47–52).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-demo-2026-11-07|stripe-apps/patterns/demo · 2026-11-07]]
