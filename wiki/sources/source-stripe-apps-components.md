---
title: "Stripe — Apps UI components"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/components"
raw_files:
  - "stripe-stripe-apps-components-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps reference described how to compose an app interface with prebuilt, customizable components. It explained which components could serve as view roots and when to switch to a dedicated task view.

## Key takeaways and detail locators

- Each view required a view component. The reference named four roots. `ContextView` displayed the app in a drawer alongside Stripe content, `FullPageView` used a full-page viewport, `SettingsView` let users change how the app worked with their account, and `SignInView` displayed a sign-in screen (L13–25).
- The guide recommended switching to `FocusView`, a child of `ContextView`, when a user began a workflow or task. This hid background details and gave the user a dedicated space to complete the task (L15–17, L62).
- The reference listed `OnboardingView` for guiding users through onboarding without specifying its place in the view hierarchy (L17–23).
- The component tables covered layout (L27–36), navigation (L38–48), content (L50–72), forms (L74–90), and charts (L92–101). Separate links pointed to design patterns, styling, and UI testing (L103–107).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-components-2026-11-07|stripe-apps/components · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-stripe-apps-components-accordion-2026-11-07|stripe-apps/components/accordion · 2026-11-07]] — Stripe Apps Accordion component for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-badge-2026-11-07|stripe-apps/components/badge · 2026-11-07]] — Stripe Apps Badge component for SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-banner-2026-11-07|stripe-apps/components/banner · 2026-11-07]] — Stripe Apps Banner component for alerts and messages, SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-barchart-2026-11-07|stripe-apps/components/barchart · 2026-11-07]] — Stripe Apps BarChart component by SDK version (v8, v9, 9Next)
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)
  - 9Next `?app-sdk-version=9Next` (uncollected)

- [[raw/stripe-stripe-apps-components-box-2026-11-07|stripe-apps/components/box · 2026-11-07]] — Stripe Apps Box component for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-button-2026-11-07|stripe-apps/components/button · 2026-11-07]] — Stripe Apps Button component for SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-buttongroup-2026-11-07|stripe-apps/components/buttongroup · 2026-11-07]] — Stripe Apps ButtonGroup component documentation for SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-checkbox-2026-11-07|stripe-apps/components/checkbox · 2026-11-07]] — Stripe Apps Checkbox component for SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-chip-2026-11-07|stripe-apps/components/chip · 2026-11-07]] — Stripe Apps Chip component documentation for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-code-2026-11-07|stripe-apps/components/code · 2026-11-07]] — Stripe Apps Code component reference for SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-contextview-2026-11-07|stripe-apps/components/contextview · 2026-11-07]] — Stripe Apps ContextView component documentation for App SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-currencyfield-2026-11-07|stripe-apps/components/currencyfield · 2026-11-07]] — Stripe Apps CurrencyField currency input documentation for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-datatable-2026-11-07|stripe-apps/components/datatable · 2026-11-07]] — Stripe Apps DataTable component documentation for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-datefield-2026-11-07|stripe-apps/components/datefield · 2026-11-07]] — Stripe Apps DateField component for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-daterangepicker-2026-11-07|stripe-apps/components/daterangepicker · 2026-11-07]] — Stripe Apps DateRangePicker component documentation for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-detailpage-2026-11-07|stripe-apps/components/detailpage · 2026-11-07]] — Stripe Apps DetailPage component for detail-style layouts, SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-detailpagepropertylist-2026-11-07|stripe-apps/components/detailpagepropertylist · 2026-11-07]] — Stripe Apps DetailPagePropertyList for Dashboard pages, SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-detailpagetable-2026-11-07|stripe-apps/components/detailpagetable · 2026-11-07]] — Stripe Apps DetailPageTable for Dashboard pages, SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-divider-2026-11-07|stripe-apps/components/divider · 2026-11-07]] — Stripe Apps Divider component documentation for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-focusview-2026-11-07|stripe-apps/components/focusview · 2026-11-07]] — FocusView component for Stripe Apps SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-formfieldgroup-2026-11-07|stripe-apps/components/formfieldgroup · 2026-11-07]] — Stripe Apps FormFieldGroup component documentation for SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-fullpageview-2026-11-07|stripe-apps/components/fullpageview · 2026-11-07]] — Stripe Apps FullPageView component for the full-page viewport, SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-icon-2026-11-07|stripe-apps/components/icon · 2026-11-07]] — Stripe Apps Icon component for SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-img-2026-11-07|stripe-apps/components/img · 2026-11-07]] — Stripe Apps Img UI component documentation for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-inline-2026-11-07|stripe-apps/components/inline · 2026-11-07]] — Stripe Apps Inline component reference for SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-linechart-2026-11-07|stripe-apps/components/linechart · 2026-11-07]] — Stripe Apps LineChart component by SDK version
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)
  - 9Next `?app-sdk-version=9Next` (uncollected)

- [[raw/stripe-stripe-apps-components-link-2026-11-07|stripe-apps/components/link · 2026-11-07]] — Stripe Apps Link UI component for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-list-2026-11-07|stripe-apps/components/list · 2026-11-07]] — Stripe Apps List component for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-menu-2026-11-07|stripe-apps/components/menu · 2026-11-07]] — Stripe Apps Menu component for SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-meterchart-2026-11-07|stripe-apps/components/meterchart · 2026-11-07]] — Stripe Apps MeterChart for proportions of a whole by SDK version
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)
  - 9Next `?app-sdk-version=9Next` (uncollected)

- [[raw/stripe-stripe-apps-components-onboardingview-2026-11-07|stripe-apps/components/onboardingview · 2026-11-07]] — Stripe Apps OnboardingView component for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-overviewpage-2026-11-07|stripe-apps/components/overviewpage · 2026-11-07]] — Stripe Apps OverviewPage layout component for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-propertylist-2026-11-07|stripe-apps/components/propertylist · 2026-11-07]] — Stripe Apps PropertyList component documentation for SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-radio-2026-11-07|stripe-apps/components/radio · 2026-11-07]] — Stripe Apps Radio component for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-searchfield-2026-11-07|stripe-apps/components/searchfield · 2026-11-07]] — SearchField component for Stripe Apps SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-select-2026-11-07|stripe-apps/components/select · 2026-11-07]] — Stripe Apps Select dropdown component for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-settingsview-2026-11-07|stripe-apps/components/settingsview · 2026-11-07]] — Stripe Apps SettingsView component for SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-signinview-2026-11-07|stripe-apps/components/signinview · 2026-11-07]] — Stripe Apps SignInView component for SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-sparkline-2026-11-07|stripe-apps/components/sparkline · 2026-11-07]] — Stripe Apps Sparkline line chart — SDK versions v8, v9 and 9Next
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)
  - 9Next `?app-sdk-version=9Next` (uncollected)

- [[raw/stripe-stripe-apps-components-spinner-2026-11-07|stripe-apps/components/spinner · 2026-11-07]] — Stripe Apps Spinner component for SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-switch-2026-11-07|stripe-apps/components/switch · 2026-11-07]] — Stripe Apps Switch component for SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-table-2026-11-07|stripe-apps/components/table · 2026-11-07]] — Stripe Apps Table component documentation for SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-tabs-2026-11-07|stripe-apps/components/tabs · 2026-11-07]] — Stripe Apps Tabs component by SDK version (v8, v9, 9Next)
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)
  - 9Next `?app-sdk-version=9Next` (uncollected)

- [[raw/stripe-stripe-apps-components-tasklist-2026-11-07|stripe-apps/components/tasklist · 2026-11-07]] — Stripe Apps TaskList component for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-textarea-2026-11-07|stripe-apps/components/textarea · 2026-11-07]] — Stripe Apps TextArea component for multiline text input, SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-textfield-2026-11-07|stripe-apps/components/textfield · 2026-11-07]] — Stripe Apps TextField component for text input, with SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-toast-2026-11-07|stripe-apps/components/toast · 2026-11-07]] — Stripe Apps Toast component for SDK versions v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)

- [[raw/stripe-stripe-apps-components-tooltip-2026-11-07|stripe-apps/components/tooltip · 2026-11-07]] — Stripe Apps Tooltip component documentation for SDK v8 and v9
  - v8 `?app-sdk-version=8` (uncollected)
  - v9 `?app-sdk-version=9` (uncollected)
