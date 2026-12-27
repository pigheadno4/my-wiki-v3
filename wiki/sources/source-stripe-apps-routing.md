---
title: "Stripe — Routing in full-page apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/routing"
raw_files:
  - "stripe-stripe-apps-routing-2026-11-07.md"
tags: [stripe, apps-ui]
---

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

- [[raw/stripe-stripe-apps-routing-2026-11-07|stripe-apps/routing · 2026-11-07]]
