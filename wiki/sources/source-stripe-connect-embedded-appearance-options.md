---
title: "November 2026 Connect embedded component appearance"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/embedded-appearance-options"
raw_files:
  - "stripe-connect-embedded-appearance-options-2026-12-29.md"
  - "stripe-connect-embedded-appearance-options-2026-11-07.md"
tags: [stripe, connect, embedded-components, appearance, web]
---

## December 29, 2026 · Supported appearance options

Developers can style all Connect embedded components in a web application through optional `appearance.variables`. The December guide allows `fontSizeBase` from `1px` to `40px`, `0.1em` to `4em` or `0.1rem` to `4rem`.

- Use supported `appearance` properties only. CSS selectors cannot override component styles. `spacingUnit` and `borderRadius` remain pixel-only. Mobile SDKs have separate references.
- Set `appearance.overlays` to `dialog` (default) or `drawer`. Neither option eliminates required popups, including user authentication.

On 2026-11-07, `fontSizeBase` supported pixels only. On 2026-12-29, the guide specifies `1px`–`40px` and adds `0.1`–`4` in `em` or `rem`. The `16px` example and pixel-only rules for `spacingUnit` and `borderRadius` stayed the same (both captures, lines 33–35). The `buttonPaddingX` example changed from `4px` to `8px` while the pixel-only rule stayed the same (both captures, line 54).

Evidence — [[raw/stripe-connect-embedded-appearance-options-2026-12-29|Supported appearance options, December 29]] · 2026-12-29 lines 11–22 for styling restrictions and popups, 24–35 for shared variables and font sizing, 54–55 for button padding and 130–136 for overlays.

Related — [[stripe]] · [[stripe-connect-embedded-components]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-connect-embedded-appearance-options-2026-12-29|December 29, 2026 · Supported appearance options]]

- [[raw/stripe-connect-embedded-appearance-options-2026-11-07|Connect embedded component appearance options, captured 2026-11-07]]
