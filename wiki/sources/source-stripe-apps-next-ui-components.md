---
title: "Stripe — Next generation UI components"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/next-ui-components"
raw_files:
  - "stripe-stripe-apps-next-ui-components-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps guide described early access to redesigned UI components through `@stripe/ui-extension-sdk/ui/next` in SDK 9.2.0 and later. It explained how to adopt components incrementally and migrate imports when upgrading to the next major SDK version.

## Key takeaways and detail locators

- Both `ui` and `ui/next` shipped in the same SDK package, so developers needed no additional installation. Separate imports allowed redesigned APIs to coexist with existing components. (L9–17)
- The guide described `ui/next` components as production-ready and eligible for bug fixes. Their APIs were frozen within the current major version, including across minor releases. (L21–23)
- Stripe reported no immediate plan for a major release. In the illustrative v9-to-v10 upgrade, `BarChart` from `ui` would become the component previously available through `ui/next`, and `ui/next` would receive a new set of changes. (L15, L27)
- On that major upgrade, code still using the old `ui` component APIs would break. Developers already using the redesigned components through `ui/next` would need to switch those imports to `@stripe/ui-extension-sdk/ui` without changing props or usage. (L29–32)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-next-ui-components-2026-11-07|stripe-apps/next-ui-components · 2026-11-07]]
