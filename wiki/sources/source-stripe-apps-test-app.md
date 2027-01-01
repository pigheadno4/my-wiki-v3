---
title: "Stripe — External testing for public apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/test-app"
raw_files:
  - "stripe-stripe-apps-test-app-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 guide described how developers could distribute public Stripe Apps to up to 25 external testers per app before Marketplace publication, manage test versions and end testing.

## Key takeaways and detail locators

- External testing required a public app uploaded from a live account, a supported Stripe sandbox or a test-only account. V1 Connect test accounts were excluded. Sandbox and test-only uploads had no standard install links, and their external test links worked only with other sandbox or test-only accounts. (L9–13)
- Developers had to create and upload the app, review the mandatory app review requirements and restrict external tests to testing purposes. They could configure testing without installing the app themselves. (L15–24)
- Developers selected the external test version under **Created apps** in the original upload account or sandbox. Live-account uploads required that account’s live mode. **Anyone with the link** allowed installations, while **Closed** prevented new installations. For OAuth apps displaying environment-specific links, developers were to send the link matching the tester’s environment. (L26–32)
- Developers had to tell users that the app was still in development and had not undergone Stripe review. Stripe advised users to install apps only from trusted developers. (L48)
- Installation required Apps administrator rights. An account with the published version already installed had to uninstall it first. Once installed, the test app was available to all account members. (L31–34, L57)
- Changing the selected external test version automatically updated the app for all current testers. (L38–44)
- Users leaving a test had to uninstall the app under **Settings > Installed Apps**. Accounts that previously had the published version could reinstall it from the App Marketplace. (L73)
- The Dashboard did not support ending an external test. Developers had to upload a new version that disabled the functionality. The guide said this version became available for external testing but did not specify whether the upload also selected it for current testers. (L30, L38–44, L78–80)

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-test-app-2026-11-07|stripe-apps/test-app · 2026-11-07]]
