---
title: "Stripe Apps UI extensions and components"
type: concept
category: technology
tags: [stripe, stripe-apps, ui-extensions]
---

## Overview

Stripe Apps can extend the Stripe Dashboard with views built using React, TypeScript and the UI Extensions SDK. The November 7, 2026 guides describe how view components determine placement and how Stripe checks component hierarchies and properties.

## Sources

- [[source-stripe-apps-experimental-ui-components]] — Stripe Apps UI Extensions SDK guide to experimental component compatibility risks and transitions to stable releases or next-major candidates.
- [[source-stripe-apps-how-ui-extensions-work]] — Dashboard UI extension runtime guide covering iframe lifetime, host rendering, asynchronous input, SDK component constraints and npm package compatibility.
- [[source-stripe-apps-in-app-analytics]] — Dashboard UI extension guide to third-party usage tracking and error monitoring with a Sentry example.
- [[source-stripe-apps-next-ui-components]] — Stripe Apps SDK 9.2.0 and later guide to `ui/next` component stability and import migration across major upgrades.
- [[source-stripe-apps-onboarding]] — Dashboard app onboarding guide covering entry-point checks, drawer and full-page behavior, and prerequisites for zero-touch onboarding.
- [[source-stripe-apps-patterns-action-buttons]] — Stripe Apps design guide to action button placement in drawers and full-page apps, including app-wide, selected-item, section and tab actions.
- [[source-stripe-apps-patterns-additional-context]] — Stripe Apps onboarding design guide covering pre-sign-in context, suggested `FocusView` use and a `SignInView` example.
- [[source-stripe-apps-patterns-back-link]] — Stripe Apps design guide to back navigation in full-page apps and drawer views, including destination labels.
- [[source-stripe-apps-patterns-chart-layout]] — Stripe Apps chart layout guide covering the next-generation chart API, sizing, Dashboard page layouts and chart state priority.
- [[source-stripe-apps-patterns-communicating-state]] — Stripe Apps design guide comparing Toast and Banner triggers, dismissal, message length, actions and app drawer placement.
- [[source-stripe-apps-patterns-demo]] — Stripe Apps onboarding design guide covering dedicated demo views and an illustrative `SignInView` description action with a demo disclosure.
- [[source-stripe-apps-patterns-empty-state]] — Stripe Apps empty-state pattern guide covering table messages, filter actions, section layouts and rendering order.
- [[source-stripe-apps-patterns-filter-controls]] — Stripe Apps filter controls guide covering suggested and active chips, table filtering order and menu limitations.
- [[source-stripe-apps-patterns-full-page-apps]] — Full-page Dashboard app design guide covering URL-driven tabs, overview charts, list-to-detail navigation and create or edit drawers.
- [[source-stripe-apps-patterns-lists]] — Stripe Apps list design guide covering drawer and full-page component choices, custom row interactions and optional navigation to detail views.
- [[source-stripe-apps-patterns-loading]] — Stripe Apps loading guide covering spinner sizes and delays, tab navigation and Button pending states.
- [[source-stripe-apps-patterns-onboarding-experience]] — Stripe Apps onboarding design guide covering required setup views, post-install and deep-link launches, and external sign-in safeguards.
- [[source-stripe-apps-patterns-progress-stepping]] — Stripe Apps design guide to progress stepping, footer placement and final actions in multi-step tasks.
- [[source-stripe-apps-patterns-redirects]] — Stripe Apps design guide to same-tab returns from external flows for Dashboard drawer and full-page apps.
- [[source-stripe-apps-patterns-settings-signin]] — Settings page onboarding guide for Connect extensions and back-end-only apps, covering conditional sign-in views and optional context.
- [[source-stripe-apps-patterns-sign-in]] — Stripe Apps sign-in template covering the conditional `SignInView` requirement, credential safety and suggested onboarding practices.
- [[source-stripe-apps-patterns-sign-out]] — Stripe Apps sign-out design guide covering user access and suggested link placement.
- [[source-stripe-apps-patterns-waiting-screens]] — Stripe Apps design guide to onboarding waiting screens, calls to action and transitions out of and back into Stripe.
- [[source-stripe-apps-pkce-oauth-flow]] — Dashboard UI extension guide to third-party PKCE OAuth authorization and user-scoped token storage.
- [[source-stripe-apps-reference-extensions-sdk-api]] — UI Extension SDK API reference covering Dashboard context, app and user permissions, authenticated requests, navigation, toast behavior and session storage.
- [[source-stripe-apps-reference-viewports]] — Stripe Apps Dashboard viewport reference covering page and object mappings, drawer precedence and fallback behavior.
- [[source-stripe-apps-route-descriptors]] — Stripe Apps UI Extensions SDK 9.2.0+ guide to Dashboard route descriptors, session-preserving navigation and passing state across viewports.
- [[source-stripe-apps-routing]] — Stripe Apps routing guide covering named full-page routes, navigation from other viewports, URL search state and redirects.

> [!warning] Contradiction
> The routing guide showed optional markers and uppercase parameter names that its preview validation rule appeared to exclude. Preview acceptance remained unresolved. See [[source-stripe-apps-routing]].

- [[source-stripe-apps-style]] — Stripe Apps styling guide covering design tokens, custom container styles, stack layouts, sizing and component-specific preset restrictions.
- [[source-stripe-apps-ui-extension-developer-tools]] — UI extension developer tools guide covering bundled TypeScript, ESLint and Jest configuration, image imports and optional migration for apps created before CLI 1.3.0.
- [[source-stripe-apps-ui-testing]] — Stripe Apps UI unit testing guide covering remote rendering, asynchronous updates, typed interactions, Jest matchers and mock context.
- [[source-stripe-apps-upgrade-stripes-ui-extension-sdk]] — Stripe Apps UI Extension SDK upgrade guide covering v9 breaking changes, import migrations and release history through 9.4.0.
- [[source-stripe-apps-using-roles-in-ui-extensions]] — Stripe Apps UI extensions guide covering Dashboard role IDs, public and private app restrictions, per-view checks and server-side authorization.

- [[source-stripe-apps-app-settings]] — Dashboard app settings guide covering `SettingsView` placement, preview and live layouts, save handling, persistence and user feedback.

> [!warning] Contradiction
> The settings guide called the Dashboard settings page the only uninstall location, while the App Installs API reference documented programmatic uninstall. See [[source-stripe-apps-app-settings]].

- [[source-stripe-apps-build-ui]] — Dashboard UI development guide covering view creation and removal, full-page prerequisites, sandbox previews, object context and third-party API restrictions.

> [!warning] Contradiction
> The guide required a non-root connect-src path but showed a root-only wildcard URL in its example manifest. Acceptance remained unresolved. See [[source-stripe-apps-build-ui]].

- [[source-stripe-apps-component-hierarchy-constraints]] — Stripe Apps UI Extensions SDK guide to parent and viewport-specific root constraints, with development diagnostics and production rendering caveats.
- [[source-stripe-apps-component-prop-validation]] — Stripe Apps guide to runtime prop validation, development preview errors and production rendering.
- [[source-stripe-apps-components]] — Stripe Apps UI component reference covering view hierarchy, task switching, and the component catalog.
- [[source-stripe-apps-deep-links]] — Stripe Apps guide to external Dashboard deep links for drawers, onboarding modals and full-page routes.
- [[source-stripe-apps-design]] — Stripe Apps design guide covering Dashboard surface selection, branding limits, required view structure and focused workflows.

## Related

- [[stripe-apps]]
- [[stripe]]

## December 2026 documentation

- [[source-stripe-stripe-apps-patterns#December 29, 2026 · Design patterns for Stripe Apps|Design patterns for Stripe Apps]] — Stripe Apps design pattern overview covering Dashboard placements and settings sign-in for apps with neither a drawer nor a full-page view.

- [[source-stripe-apps-routing#December 29, 2026 · Routing|Routing]] — Stripe Apps full-page routing guide covering preview path validation, route layouts, cross-viewport navigation, URL search state and redirects.
- [[source-stripe-apps-reference-extensions-sdk-api#December 29, 2026 · UI Extension SDK API reference|UI Extension SDK API reference]] — Stripe Apps UI Extension SDK API reference for Dashboard view context, full-page routing, permissions and utility functions.
- [[source-stripe-apps-upgrade-stripes-ui-extension-sdk#December 29, 2026 · Upgrade Stripe's UI extension SDK|Upgrade Stripe's UI extension SDK]] — Stripe Apps UI extension SDK upgrade guide covering v9 breaking changes and the stable `ListPage` import in 9.5.0.
- [[source-stripe-apps-pkce-oauth-flow#December 29, 2026 · Add authorization flows|Add authorization flows]] — Stripe Dashboard UI extension guide to third-party PKCE OAuth, redirect registration across app ID changes and user-scoped token storage.
- [[source-stripe-apps-patterns-full-page-apps#December 29, 2026 · Full-page apps|Full-page apps]] — Stripe Apps full-page Dashboard guide to choosing `FullPageView`, `ListPage` or `DetailPage` and routing from tabs and tables to details.
- [[source-stripe-apps-design#December 29, 2026 · Design your app|Design your app]] — Stripe Apps design guide to Dashboard drawer and full-page placement, view roots, routing and branding.
- [[source-stripe-apps-patterns-empty-state#December 29, 2026 · Empty state for Stripe Apps|Empty state for Stripe Apps]] — Stripe Apps empty-state guide for full-page lists, embedded tables, individual sections and rendering order, with the stable `ListPage` import from SDK `9.5.0`.
- [[source-stripe-apps-patterns-filter-controls#December 29, 2026 · Filter controls|Filter controls]] — Stripe Apps guide to choosing `ListPage` filters for full-page lists or `Chip` filter bars for tables within other layouts.
- [[source-stripe-apps-patterns-onboarding-experience#December 29, 2026 · Onboarding for Stripe Apps|Onboarding for Stripe Apps]] — Stripe Apps onboarding guide covering modal launch options, full-page setup checks, completion routing and external sign-in safeguards.
- [[source-stripe-apps-component-hierarchy-constraints#December 29, 2026 · Component hierarchy constraints|Component hierarchy constraints]] — Stripe Apps UI Extensions SDK guide to allowed component parents, viewport roots and `FocusView` placement.
- [[source-stripe-apps-patterns-lists#December 29, 2026 · Lists for Stripe Apps|Lists for Stripe Apps]] — Stripe Apps guide to choosing a dedicated `ListPage`, an embedded `DataTable` or a compact `List` and configuring row interactions.
- [[source-stripe-apps-patterns-waiting-screens#December 29, 2026 · Waiting screens for Stripe Apps|Waiting screens for Stripe Apps]] — Stripe Apps design guide to onboarding waiting screens and choosing `ContextView` or `FullPageView` for the app layout.
- [[source-stripe-apps-patterns-sign-in#December 29, 2026 · Sign in template for Stripe Apps|Sign in template for Stripe Apps]] — Stripe Apps sign-in template covering `SignInView`, credential safety and how to require sign-in across full-page app URLs.
- [[source-stripe-apps-patterns-communicating-state#December 29, 2026 · Communicating state for Stripe Apps|Communicating state for Stripe Apps]] — Stripe Apps design guide to choosing Toast or Banner and placing messages in drawer views and full-page apps.
- [[source-stripe-apps-patterns-progress-stepping#December 29, 2026 · Progress stepping for Stripe Apps|Progress stepping for Stripe Apps]] — Stripe Apps design guide to multi-step tasks and how `FocusView` preserves users’ place in full-page apps.
- [[source-stripe-apps-patterns-sign-out#December 29, 2026 · Sign out for Stripe Apps|Sign out for Stripe Apps]] — Stripe Apps sign-out design guide covering drawer and full-page link placement and restricted settings access.
