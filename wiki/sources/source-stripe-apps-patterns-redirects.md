---
title: "Stripe — Return users to the Dashboard after an external flow"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/redirects"
raw_files:
  - "stripe-stripe-apps-patterns-redirects-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps guide described how to return users to the Dashboard after visiting the app’s own site for tasks such as signing in or finishing setup. The recommended destination depended on how the app appeared in the Dashboard.

## Key takeaways and detail locators

- The guide recommended a call-to-action button that let users resume their workflow in the same tab. It also advised making the next step clear and keeping the external flow visually consistent with the app. (L17–19)
- For a drawer app, the button should return users to the relevant Dashboard page, such as Customers, with the app’s drawer open. (L24–26)
- For a full-page app, the button should return users to the route where they could continue, such as the overview tab. (L27)
- The guide linked to separate deep-link instructions for each destination and to search parameter guidance for restoring full-page view state. (L26–27)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-redirects-2026-11-07|stripe-apps/patterns/redirects · 2026-11-07]]
