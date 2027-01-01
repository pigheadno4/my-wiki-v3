---
title: "Stripe — In-app analytics and error monitoring"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/in-app-analytics"
raw_files:
  - "stripe-stripe-apps-in-app-analytics-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 guide described how Dashboard UI extensions could send post-install usage events and errors to a third-party service, using Sentry as an example. It distinguished these interactions from the installation and listing-view counts available through App analytics.

## Key takeaways and detail locators

- The example required a routed `stripe.dashboard.fullpage` view, an onboarding view, a Sentry project with Logs enabled, its DSN and the Sentry React SDK. For a v2 manifest with a `ui` directory, the guide instructed developers to install the SDK there. Other services could use equivalent calls. (L11–19)
- UI extensions could send requests only to URLs listed in the manifest’s `connect-src`. The guide used `stripe apps grant url` with the ingest URL and a purpose. Each URL required HTTPS and a path. A trailing slash allowed all paths beneath it. The Sentry example used the DSN host with `/api/`. (L21–41)
- The example initialized Sentry at the top of each view component to capture first-render events and attached the account ID from the view context to errors and logs. Views in the same frame shared one client, so only the first initialization took effect. A shared tracking helper sent usage events to Sentry Logs. (L43–75)
- The guide inferred onboarding drop-off from the last `onboarding.step_viewed` event without a subsequent `onboarding.completed` event. The Dashboard could terminate the app before effect cleanup ran, making a final unmount event unreliable. (L77–99, L218)
- The full-page example tracked route keys and parameters through `useAppRoute`, which worked only inside `AppRouter`. The guide placed the tracking hook in components rendered by the routes. (L118–137)
- `Sentry.init` captured uncaught errors and unhandled promise rejections. To report render errors, tag the viewport and show a fallback, the example wrapped `AppRouter` in `Sentry.ErrorBoundary` inside `FullPageView`, preserving the required root. The onboarding boundary wrapped the children of `OnboardingView`. (L139–187)
- The full-page view installed a `securitypolicyviolation` listener once. It grouped content security policy violations by directive and blocked host. For non-request violations, `blockedURI` could be a keyword. An `Img` blocked by `image-src` fired no such event and escaped this monitor. (L189–214, L219)
- The app had no `localStorage` access. `useStorage` shared onboarding progress across views within a session. Resuming progress across sessions required storing it in the app’s back end. (L220)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-in-app-analytics-2026-11-07|stripe-apps/in-app-analytics · 2026-11-07]]
