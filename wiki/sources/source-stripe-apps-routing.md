---
title: "Stripe — Routing in full-page apps"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/routing"
raw_files:
  - "stripe-stripe-apps-routing-2026-12-29.md"
  - "stripe-stripe-apps-routing-2026-11-07.md"
tags: [stripe, apps-ui]
---

## December 29, 2026 · Routing

Stripe Apps developers can map named routes to Dashboard URLs so users can bookmark, share and revisit full-page views. The December 29, 2026 guide clarifies preview validation and directs developers to render each route’s required root layout inside its render function.

- Install the latest Stripe Apps CLI plugin. Adding `stripe.dashboard.fullpage` to an existing app requires SDK `9.2.1` or later and `stripe apps add view`. Define routes with `createRoutes()`, supply them through `NavigationProvider` and render `AppRouter` in the full-page view (L13–22, L139–179).
- In preview, paths must start with `/` and avoid empty segments and duplicate parameter names. Static segments allow lowercase letters, numbers, hyphens and underscores. Parameter names allow letters, numbers and underscores but cannot start with a number. A wildcard (`*` or `*?`) must occupy the entire final segment (L93–113).
- Only the full-page viewport supports URL synchronization, `AppRouter`, `useAppRoute`, `navigateToAppRoute`, `Redirect` and the search hooks. Other viewports can link through `createAppRoute` or respond to events with `navigateToDashboardRoute(createAppRoute(...))` (L319–385).

On November 7, 2026, the blanket preview character rule appeared to exclude optional markers and uppercase parameter names shown in examples (L93–104). On December 29, 2026, separate static and parameter rules, explicit optional syntax and corrected camelCase examples resolve that documentation ambiguity (L93–113). November 7 allowed wrapping `AppRouter` in a shared `FullPageView` (L172). December 29 directs developers to render required root layouts per route because components such as `FullPageView` cannot be nested inside another component (L181–204). Both captures retain the same setup and viewport restrictions (November 7 L17–22, L372–381, December 29 L17–22, L376–385).

Evidence — [[raw/stripe-stripe-apps-routing-2026-12-29|Routing, December 29]] · Path patterns L93–113, Wire up the AppRouter L162–204, API support by viewport L376–385, search parameter updates and encoding L434–559, unmatched and legacy redirects L206–215 and L565–598.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Stripe Apps guide described how `@stripe/ui-extension-sdk/navigation` mapped named routes to Dashboard URLs in full-page apps. Users could bookmark and share views, preserve filters in the URL and navigate with browser history. The guide also covered how other viewports could open full-page routes.

## Key takeaways and detail locators

- The guide called for the latest Stripe Apps CLI plugin and a `stripe.dashboard.fullpage` viewport. Adding that viewport to an existing app required SDK `9.2.1` or later and `stripe apps add view` (L17–22).
- `createRoutes()` mapped names to path patterns and render functions. Declaring `RouteRegister` enabled TypeScript checks for route names and parameters. Render functions received the extracted parameters and extension context (L30–81, L106–126).
- The guide recommended one `NavigationProvider` near each view’s root. In the full-page view, `AppRouter` matched the URL and rendered the route. Components inside it could read the active route with `useAppRoute()` (L130–170, L383–399).
- Only `stripe.dashboard.fullpage` synchronized with the Dashboard URL and supported `AppRouter`, `useAppRoute`, `navigateToAppRoute`, `Redirect` and both search hooks. All viewports supported `createAppRoute` for links and `navigateToDashboardRoute` for event-driven navigation. Drawers and settings could reuse the full-page route config and call `navigateToDashboardRoute(createAppRoute(...))` (L225–242, L315–381).
- With `redirectOnNotFound` configured, `AppRouter` replaced an unmatched URL in browser history with the specified route. For previously published paths, the guide recommended keeping explicit routes that rendered `Redirect` and forwarded any supplied parameters to the named destination (L201–209, L561–598).
- Passing an object to the `useAllSearchParams()` setter replaced the entire parameter set. A functional update could retain other values by spreading the previous state. `useSearchParam()` preserved other keys, accepted `undefined` to remove its key and wrote an explicitly set default value to the URL (L430–488).
- Search values supported strings, `null`, `undefined`, arrays and nested objects. Numbers and booleans were unsupported as direct values. Arrays used numbered keys and objects used bracketed keys. Search state omitted nullish values, empty arrays and objects, and objects containing only nullish values. Both hooks hid the Dashboard URL’s `app` prefix. Numeric text required conversion when read (L490–525).
- `createAppRoute` accepted `searchParams` to preset a destination from any supported viewport. Writes through either search hook replaced the current history entry by default. Setting `replace` to `false` added an entry (L378–381, L527–555).

> [!warning] Contradiction
> The guide showed optional segments marked with `?` and parameter names containing uppercase letters, such as `:invoiceId?` (L93–102). Its preview runtime validation rule allowed only lowercase alphanumeric characters, hyphens and parameter colons within segments (L104). Whether preview accepted those examples remained unresolved.

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-routing-2026-12-29|December 29, 2026 · Routing]]

- [[raw/stripe-stripe-apps-routing-2026-11-07|stripe-apps/routing · 2026-11-07]]
