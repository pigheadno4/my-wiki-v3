---
title: "November 2026 Connect embedded component appearance"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/embedded-appearance-options"
raw_files:
  - "stripe-connect-embedded-appearance-options-2026-11-07.md"
tags: [stripe, connect, embedded-components, appearance, web]
---

## November 2026 Connect embedded component appearance

The November 7, 2026 [[stripe|Stripe]] reference describes the supported `appearance` options for web Connect embedded components. Use the supported properties to change component styles. Styles inside the components cannot be overridden with external CSS selectors or other mechanisms. Mobile `variables` are documented separately for iOS and Android (raw lines 9–22).

### Shared variables and overlays

Optional `appearance.variables` apply across the application's Connect embedded components. `fontFamily` overrides an inherited font. `fontSizeBase`, `spacingUnit` and `borderRadius` are pixel-only. Listed variables cover color, buttons, actions, badges, forms, typography and overlays. `overlayZIndex` is numeric. Inspect the per-variable tables for formats and units. Values in the example column are examples (raw lines 24–128).

`appearance.overlays` chooses `dialog` by default or `drawer`. This setting does not remove necessary popups. When the component presents user authentication, the guide says it always appears in a popup. There is no invalid-value fallback, rendering or accessibility test result in this capture (raw lines 13–22 and 130–136).

## Related Pages

- [[source-stripe-connect-build-full-embedded-integration#Account Sessions, components and onboarding]] — Full web integration and components.
- [[source-stripe-api-account-sessions#Related Pages]] — Separate session and component enablement.
- [Connect embedded component customization](https://docs.stripe.com/connect/customize-connect-embedded-components.md) — Preview and snippet generation.

## Raw Sources

- [[raw/stripe-connect-embedded-appearance-options-2026-11-07|Connect embedded component appearance options, captured 2026-11-07]]
