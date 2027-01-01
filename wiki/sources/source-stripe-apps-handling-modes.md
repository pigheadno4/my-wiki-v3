---
title: "Stripe — Handling app installation modes and sandbox webhooks"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/handling-modes"
raw_files:
  - "stripe-stripe-apps-handling-modes-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 Stripe Apps guide described how installation environments and public or private distribution affected webhook delivery. It also covered Marketplace sandbox trials and developers’ responsibilities for OAuth installation links.

## Key takeaways and detail locators

- Users could choose an environment during installation and install the app in another environment through the Dashboard. Apps using OAuth API access or an external install URL were excluded from the Marketplace’s `Try it in a sandbox` option. The exclusion applied only to that trial option. (L9–21)
- Every Stripe account included a test mode sandbox that shared some live-mode settings and could not be deleted. Apps listening for events on installing users’ accounts needed additional setup for test mode and general sandboxes. Stripe recommended configuring webhook endpoints for live mode and both sandbox types. (L26, L35)
- For live-only or test-mode-only installations, Stripe sent applicable events to the corresponding environment’s endpoints. For a public app installed in both, test mode events went to both sets of endpoints, while live events went only to live endpoints. (L28–30)
- Private app events stayed within the installation environment, including the specific general sandbox where the app was installed. For a public app installed in a general sandbox, Stripe sent events to the developer’s managed sandbox endpoints. (L31–33)
- OAuth installation started within the developer’s platform. The Dashboard supplied installation links for test mode and general sandboxes, and developers were responsible for implementing those links to support each environment. (L39–44)

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-handling-modes-2026-11-07|stripe-apps/handling-modes · 2026-11-07]]
