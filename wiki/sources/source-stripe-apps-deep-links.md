---
title: "Stripe — Add deep links to Dashboard apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/deep-links"
raw_files:
  - "stripe-stripe-apps-deep-links-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps guide described how external links could open an app’s drawer, onboarding modal or full-page view in the Dashboard. It required an app with UI functionality and directed developers to use route descriptors for navigation within the app.

## Key takeaways and detail locators

- The guide covered external websites, emails and OAuth authorization workflows. It recommended sharing live mode URLs with users who had installed the app. (L9–15, L109)
- Both URL formats used the installation account’s `acct_` ID and the app ID from the manifest. All sandboxes, including the test mode sandbox, used `/test/` after the account ID. Live mode omitted that segment. (L26–36, L45–53, L75–83)
- For a Dashboard page with a defined view, the `apps` query parameter identified the app and targeted `drawer` or `modal`. The format specified a manifest viewport ID as the value, but the examples left it empty without explaining what an empty value meant. The guide recommended `apps` and reported that `open_drawer_app` still worked for backward compatibility. (L19–38, L40–65)
- Full-page URLs used `/app/` followed by the app ID and an optional path matching the app’s route configuration. Omitting the path opened the root route. The guide advised redirecting the old path after changing a shared route. (L68–105)
- If the user had not installed the app, a drawer or modal link led to a closed app that could not open in the Dashboard. A full-page link showed an error page with a link to the app’s Stripe App Marketplace listing. (L109)
- The guide advised testing as a signed-in user who had installed the app. Troubleshooting covered the app and account IDs, installation for that account, and either a view on the target Dashboard page or the `stripe.dashboard.fullpage` viewport for full-page links. (L111–122)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-deep-links-2026-11-07|stripe-apps/deep-links · 2026-11-07]]
