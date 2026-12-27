---
title: "Stripe — Add an app settings page"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/app-settings"
raw_files:
  - "stripe-stripe-apps-app-settings-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps guide described how uploading an app created a Dashboard settings page and how developers could use `SettingsView` to collect configuration values, persist them through a back end or third-party service, and communicate save status to users.

## Key takeaways and detail locators

- The guide illustrated account-wide configuration with a one-week payment synchronization setting that affected all users on the account. It also recommended the settings page for linking external accounts and authenticating users. (L13–16)
- The default page included app details and reporting and uninstall controls. Developers could not remove the uninstall button. (L17–21)
- `stripe apps add settings` generated a view in `src/views`. The manifest paired a React component with the `settings` viewport under `ui_extension.views`. `SettingsView` appeared outside the app drawer and was independent of any specific object. (L32–59)
- Developer preview showed a smaller view, while live mode used the full screen. The guide gave separate Dashboard URLs for local preview and the uploaded app’s settings page. (L30, L61–65)
- Clicking Save triggered `onSave`. Each form field needed a `name` attribute to serve as the key for its value. The app was responsible for applying the settings and connecting to storage for later retrieval. (L67–71, L102–114, L123–125)
- The feedback example used `statusMessage` to show saving, success and caught errors. It set the success message after reading the response body without checking the HTTP status. The guide also allowed custom feedback using UI components. (L129–136, L148–181, L197)

> [!warning] Contradiction
> The guide called the settings page the only place to uninstall an app (L17), while the App Installs API reference documented a programmatic uninstall endpoint. The Dashboard wording cannot establish an API restriction.

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-app-settings-2026-11-07|stripe-apps/app-settings · 2026-11-07]]
