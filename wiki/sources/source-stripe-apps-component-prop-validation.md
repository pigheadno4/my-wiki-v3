---
title: "Stripe — Component prop validation"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/component-prop-validation"
raw_files:
  - "stripe-stripe-apps-component-prop-validation-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps guide described how Stripe checked UI component props against their schemas at runtime and how validation failures affected development previews and production rendering.

## Key takeaways and detail locators

- In a development preview, an invalid prop raised an error and stopped the affected view from rendering. The error identified the component, prop, expected value and received value (L13).
- In production, Stripe silently removed invalid props before rendering. An invalid nested value caused removal of the entire top-level prop. Valid props continued to render, but the component could fall back to a default value or look different (L15).
- The guide illustrated a validation error with `type="success"` on a `Badge`. It advised reading the `Info` line first when present, then comparing the error with the component’s prop reference (L19–29).
- The `Expected` line guided the fix. Developers could add a missing required prop, supply the expected data type without relying on automatic conversion, use an exact listed value or consult the prop reference for other constraints (L33–40).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-component-prop-validation-2026-11-07|stripe-apps/component-prop-validation · 2026-11-07]]
