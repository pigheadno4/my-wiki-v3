---
title: "Stripe — Upgrading the UI Extension SDK"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/upgrade-stripes-ui-extension-sdk"
raw_files:
  - "stripe-stripe-apps-upgrade-stripes-ui-extension-sdk-2026-12-29.md"
  - "stripe-stripe-apps-upgrade-stripes-ui-extension-sdk-2026-11-07.md"
tags: [stripe, apps-ui]
---

## December 29, 2026 · Upgrade Stripe's UI extension SDK

Stripe Apps SDK 9.5.0 moves `ListPage` to the stable `@stripe/ui-extension-sdk/ui` import. Developers can retain existing props and behavior while updating the import.

- Stripe recommends running `stripe plugin upgrade apps` before upgrading the SDK. After installing v9, review visual changes and investigate invalid prop values flagged by TypeScript. Runtime validation errors can crash the app. (L11–19, L98)
- For v9, remove `onKeyPress` from `TextArea` and `TextField`. Update `DateField.onChange` to receive the value directly instead of the event. See the 9.0.0 entry for other removed props and replacements. (L23–30, L107–115)
- Version 9.5.0 adds `ListPage` search, filtering, sorting and row options. It also fixes `stripeApiFetch` so Stripe API paths such as `/v1/charges` work alongside full URLs. Paths previously failed in the Dashboard with `Invalid URL`. (L48–55)

On November 7, 2026, the changelog ended at 9.4.0 and listed `ListPage` as experimental in 9.2.0 (L35–43, L47–53, L59–65). On December 29, 2026, the 9.5.0 entry and import guide moved `ListPage` alongside the three previously stable components (L32–49). The `TextField` table entry changed from an unspecified `onChange` signature change to removal of `onKeyPress`, which both 9.0.0 changelogs already recorded. The revised table does not establish a reversal of the callback change (November 7 L31, L99, December 29 L30, L113).

Evidence — [[raw/stripe-stripe-apps-upgrade-stripes-ui-extension-sdk-2026-12-29|Upgrade Stripe's UI extension SDK, December 29]] · December 29, 2026, Import path changes L32–42, Changelog 9.5.0 L46–59 and 9.0.0 L107–115.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide documented how to upgrade Stripe Apps to version 9 of `@stripe/ui-extension-sdk`, including runtime prop validation, breaking component changes and stable import paths. Its changelog covered releases from 1.1.6 through 9.4.0.

## Key takeaways and detail locators

- Stripe recommended running `stripe plugin upgrade apps` before updating the SDK. After upgrading, developers were advised to review visual changes and investigate TypeScript errors involving invalid props, which could lead to runtime validation errors that crashed the app. (L11–19, L84)
- In 9.0.0, `DateField.onChange` began receiving the value directly instead of the change event. The guide also reported a changed `TextField.onChange` signature without specifying its replacement. `FormFieldGroup` changed its layout values from `row` and `column` to `horizontal` and `vertical` and lost its `invalid` prop. (L23–31, L96–101)
- Version 9.0.0 replaced `tabKey` with `id` on `Tab` and `TabPanel`, and `onClose` with `setShown` on `FocusView`. For `Box` and `Inline` CSS, `backgroundColor` and `stack` replaced `background` and `layout`. The release also removed `className` from `Button` and `Link` and `onKeyPress` from `TextArea` and `TextField`. (L93–99)
- The guide moved `DataTable`, `DetailPage` and `PageModule` imports from `@stripe/ui-extension-sdk/ui/experimental` to `@stripe/ui-extension-sdk/ui` without changing their props or behavior. The 9.2.0 entry listed `ListPage` under the experimental path, where components could change before stable release. It listed next-generation tabs and charts separately under `@stripe/ui-extension-sdk/ui/next`. (L35–43, L59–65)
- The changelog recorded the introduction of `FullPageView` and full-page routing APIs in 9.2.0. That entry did not establish the minimum supported SDK version for setting up a full-page app. Versions 9.3.0 and 9.4.0 added search parameter hooks and further navigation and view options. (L47–62)
- Some deprecation notices were withdrawn. Version 8.0.0 deprecated `value` on `TextArea`, `TextField` and `Select` and `checked` on `Checkbox`, `Radio` and `Switch`. Version 8.9.0 removed those notices and added notices for `Box` and `Inline` CSS border color properties, which 8.9.2 then withdrew. (L116–122, L130–139, L194–197)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-upgrade-stripes-ui-extension-sdk-2026-12-29|December 29, 2026 · Upgrade Stripe's UI extension SDK]]

- [[raw/stripe-stripe-apps-upgrade-stripes-ui-extension-sdk-2026-11-07|stripe-apps/upgrade-stripes-ui-extension-sdk · 2026-11-07]]
