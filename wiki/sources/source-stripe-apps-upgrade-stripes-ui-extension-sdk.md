---
title: "Stripe — Upgrading the UI Extension SDK"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/upgrade-stripes-ui-extension-sdk"
raw_files:
  - "stripe-stripe-apps-upgrade-stripes-ui-extension-sdk-2026-11-07.md"
tags: [stripe, apps-ui]
---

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

- [[raw/stripe-stripe-apps-upgrade-stripes-ui-extension-sdk-2026-11-07|stripe-apps/upgrade-stripes-ui-extension-sdk · 2026-11-07]]
