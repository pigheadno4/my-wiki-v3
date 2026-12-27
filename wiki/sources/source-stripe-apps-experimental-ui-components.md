---
title: "Stripe — Experimental UI components"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/experimental-ui-components"
raw_files:
  - "stripe-stripe-apps-experimental-ui-components-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps guide described the UI Extensions SDK’s experimental components, their compatibility risks and the two paths they could take after development.

## Key takeaways and detail locators

- `@stripe/ui-extension-sdk/ui/experimental` exposed components in active development for early experimentation. They were not production-ready, and their APIs could change without warning in any minor SDK release. Stripe advised against shipping them to users if the app could not tolerate breaking changes. (L9)
- Components that completed development without breaking changes moved directly to `@stripe/ui-extension-sdk/ui` as stable releases. (L13–15, L21)
- Components with breaking changes moved to `@stripe/ui-extension-sdk/ui/next` as stable candidates for the next major SDK version. The guide linked to [Next generation UI components](https://docs.stripe.com/stripe-apps/next-ui-components.md) for further reading. (L16, L22)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-experimental-ui-components-2026-11-07|stripe-apps/experimental-ui-components · 2026-11-07]]
