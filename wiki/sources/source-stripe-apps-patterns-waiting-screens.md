---
title: "Stripe — Waiting screens for Stripe Apps"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/waiting-screens"
raw_files:
  - "stripe-stripe-apps-patterns-waiting-screens-2026-12-29.md"
  - "stripe-stripe-apps-patterns-waiting-screens-2026-11-07.md"
tags: [stripe, apps-ui]
---

## December 29, 2026 · Waiting screens for Stripe Apps

For a full-page Stripe app, render onboarding waiting-screen content inside `FullPageView`. The sample uses `ContextView` to show users what remains to be done.

- Create an app first. Use waiting screens to explain expected wait times, next steps and what is happening when users return to Stripe.
- Keep explanations concise. Add a call to action only if it advances onboarding or provides context needed for the next step.
- Stripe discourages taking users outside Stripe to connect to your account. If necessary, explain the transition clearly on the waiting screen.

On November 7, 2026, the guide introduced only the `ContextView` example (L29). On December 29, 2026, it added an instruction to use `FullPageView` for the same content in full-page apps (L29). The prerequisite, onboarding guidance and JSX sample were unchanged in both captures (L9–25, L31–82).

Evidence — [[raw/stripe-stripe-apps-patterns-waiting-screens-2026-12-29|Waiting screens for Stripe Apps, December 29]] · Before you begin and Suggested use, L11–25. Example, L29 for view selection and L31–82 for the `ContextView` sample.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-stripe-apps-patterns-waiting-screens-2026-12-29|December 29, 2026 · Waiting screens for Stripe Apps]]

- [[raw/stripe-stripe-apps-patterns-waiting-screens-2026-11-07|stripe-apps/patterns/waiting-screens · 2026-11-07]]
