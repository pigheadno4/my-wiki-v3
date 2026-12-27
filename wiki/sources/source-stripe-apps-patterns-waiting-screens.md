---
title: "Stripe — Waiting screens for Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/waiting-screens"
raw_files:
  - "stripe-stripe-apps-patterns-waiting-screens-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps design guide recommended using waiting screens during onboarding to explain expected wait times, current progress and next steps.

## Key takeaways and detail locators

- The guide listed creating an app as a prerequisite (L11–13).
- When users returned to Stripe during onboarding, the guide suggested explaining what was happening. It discouraged taking users outside Stripe to connect to the app provider’s account and recommended clearly explaining the transition when necessary (L17–18, L24–25).
- The guide recommended adding a call to action only when it advanced onboarding or supplied context users needed for the next step. It advised keeping the wording concise and limiting explanations to what users needed (L20–22).
- The `ContextView` example showed a clock icon, a SuperTodo onboarding prompt, a “Finish onboarding” button and a “Start over.” link. The sample supplied no click handler or link destination and did not document what either control executed (L29–82).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-waiting-screens-2026-11-07|stripe-apps/patterns/waiting-screens · 2026-11-07]]
