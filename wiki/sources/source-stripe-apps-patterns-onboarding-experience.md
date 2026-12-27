---
title: "Stripe — Onboarding for Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/onboarding-experience"
raw_files:
  - "stripe-stripe-apps-patterns-onboarding-experience-2026-11-07.md"
tags: [stripe, apps-ui]
---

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

- [[raw/stripe-stripe-apps-patterns-onboarding-experience-2026-11-07|stripe-apps/patterns/onboarding-experience · 2026-11-07]]
