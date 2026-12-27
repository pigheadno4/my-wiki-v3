---
title: "Stripe — Style your app"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/style"
raw_files:
  - "stripe-stripe-apps-style-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps guide described how to use design tokens to style Dashboard UI components, arrange children in stacks and control sizing. It distinguished custom styles for `Box` and `Inline` from the component-specific controls available for preset styles.

## Key takeaways and detail locators

- `Box` and `Inline` accepted custom styles through the `css` prop. TypeScript exposed the available tokens for editor completion. The guide directed developers to use `font` and `fontWeight` because arbitrary font faces and styles were unavailable. (L14–34)
- Both containers supported `backgroundColor`, `keyline`, `color`, `font` and `textTransform`. The guide documented text overflow, wrapping and `textAlign` specifically for `Box`. Icons matched surrounding text unless given a contrasting `fill`. The capture omitted the announced color, font, text transformation and alignment value lists. (L36–131)
- A `Box` controlled its children’s layout through `stack` values `x` for horizontal, `y` for vertical and `z` for layered arrangements. Other containers such as `List` handled layout automatically. Horizontal examples showed default `alignX` stretching, fractional widths, distribution, dividers, wrapping and separate horizontal and vertical gaps. (L133–347)
- The layout property table covered alignment, distribution, overflow and wrapping. The spacing table mapped margin, padding and gap tokens from `0` at 0px through `xxlarge` at 48px. (L349–378)
- Width and height supported fractions in halves, thirds, quarters, fifths, sixths and twelfths. The sizing token `fill` matched the container at 100%. For content-based `Box` sizing, `min` took every wrapping opportunity, `max` kept text unwrapped even if it overflowed, and `fit` filled available space up to the content’s maximum size. (L380–411)
- Preset controls varied by component. Chips automatically adjusted their appearance according to implemented callbacks, and those details could not be overridden. Buttons offered selectable presets through a prop. Icons supported the specific CSS property `fill` for color. (L413–427)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-style-2026-11-07|stripe-apps/style · 2026-11-07]]
