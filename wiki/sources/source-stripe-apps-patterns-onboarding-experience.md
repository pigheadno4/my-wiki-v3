---
title: "Stripe — Onboarding for Stripe Apps"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/onboarding-experience"
raw_files:
  - "stripe-stripe-apps-patterns-onboarding-experience-2026-12-29.md"
  - "stripe-stripe-apps-patterns-onboarding-experience-2026-11-07.md"
tags: [stripe, apps-ui]
---

## December 29, 2026 · Onboarding for Stripe Apps

Stripe Apps developers can guide users through required setup in a Dashboard modal. In a full-page app, the scope of required setup determines whether to gate every route or leave unaffected features accessible.

- Create an app first. Keep setup brief, include authorization to connect users’ Stripe accounts to your product and skip irrelevant steps. For required setup before app use, use `OnboardingView` in the `onboarding` viewport with a primary action per step. Don’t use it for new feature guidance, promotions or large unrelated documents. (L11–29)
- Set the post-install action to `onboarding`, use the `onboarding` route descriptor inside the app or target `modal` in external deep links. Pass context to `environment.queryParams` through `envParams` or `app_`-prefixed deep-link parameters, respectively. (L31–46)
- Users can skip post-install setup. If the entire full-page app requires setup, check completion before rendering the router and show a setup prompt in `FullPageView` until complete. For partial setup, prompt on the overview tab and use empty states where data is unavailable. Completion returns users to their starting page. To open the full-page app after post-install onboarding, set `OnboardingView`’s `redirectOnComplete` to `fullpage`. (L49–91)

November 7, 2026 described post-install launch and deep links from the drawer or external sources (L29–33). December 29, 2026 distinguishes in-app route descriptors from external modal deep links, specifies how each passes context and adds full-page setup checks and completion routing (L31–46, L49–93). Both captures retain required setup views, usage restrictions and external sign-in safeguards (November L23–27, L35–44, December L25–29, L95–102).

Evidence — [[raw/stripe-stripe-apps-patterns-onboarding-experience-2026-12-29|Onboarding for Stripe Apps, December 29]] · Launch the onboarding flow (L31–46), Onboard users in a full-page app (L49–93) and Sign-in flow (L95–102).

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Stripe Apps guide described how to design a brief onboarding flow that connects users’ Stripe accounts to a product, communicates required setup tasks and handles sign-in.

## Key takeaways and detail locators

- The guide assumed an existing app and recommended requesting only necessary information, adapting setup to user needs and prioritizing tasks needed to start using the app. (L9–23)
- When setup was required before using the app, the guide directed developers to use `OnboardingView` in the `onboarding` viewport and provide a primary action for each step. It prohibited using that component for new feature guidance, promotional offers or large documents unrelated to onboarding. (L25–27)
- The guide recommended launching onboarding as a post-install action. Deep links could also launch it from the app drawer, email or another source. It illustrated passing context through `environment.queryParams` with `?app_task=rewardsConfig` to resume at a specific step and `?app_source=email` to track the entry source. (L29–33)
- Developers were to detect existing product accounts and minimize sign-in steps. When setup required sign-in, the guide directed them to include `SignInView` as an onboarding step. (L35–40)
- When sign-in required an external site, sensitive credentials had to be collected on that site and never within the Stripe Dashboard. The guide required redirecting users back to Stripe after sign-in was complete. (L42–44)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-onboarding-experience-2026-12-29|December 29, 2026 · Onboarding for Stripe Apps]]

- [[raw/stripe-stripe-apps-patterns-onboarding-experience-2026-11-07|stripe-apps/patterns/onboarding-experience · 2026-11-07]]
