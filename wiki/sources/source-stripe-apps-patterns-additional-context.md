---
title: "Stripe — Additional context before sign-in for Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/additional-context"
raw_files:
  - "stripe-stripe-apps-patterns-additional-context-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps onboarding guide recommended a separate screen when users need extra information before signing in, so the sign-in screen stays focused on onboarding tasks.

## Key takeaways and detail locators

- The guide listed creating an app as a prerequisite. It suggested using `FocusView` for extra context or an app demo and keeping explanations brief and relevant to the task (L11–18).
- The JSX example used `SignInView` with a primary sign-in action and a sign-up link in the footer. It set `descriptionActionLabel` and `descriptionActionTitle` to “Learn more” and supplied a screenshot and an explanation of why importing SuperTodo data required connecting the account to Stripe through `descriptionActionContents` (L23–48). The sample did not show how `FocusView` relates to those properties.

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-additional-context-2026-11-07|stripe-apps/patterns/additional-context · 2026-11-07]]
