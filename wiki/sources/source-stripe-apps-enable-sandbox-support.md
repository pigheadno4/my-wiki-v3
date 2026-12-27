---
title: "Stripe — Enable sandbox support for your public app"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/enable-sandbox-support"
raw_files:
  - "stripe-stripe-apps-enable-sandbox-support-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 guide described how developers could enable general sandbox installations for public Stripe Apps, configure environment-specific API access and webhooks, and validate an installation before Marketplace review.

## Key takeaways and detail locators

- Enabling general sandbox installs automatically created a managed sandbox in the developer’s account, named after the app’s public ID. It handled API requests and webhook events from users’ general sandbox installs and could not be deleted. Changes there did not affect live or test mode sandbox installs. Some existing accounts also had a test mode sandbox. (L13, L23–37)
- The guide called for checking the Stripe CLI and Stripe Apps plugin before upload and specified version 1.19.0 or later, illustrated by the Apps plugin upgrade. The public app manifest example set `sandbox_install_compatible` to `true`. (L39–50, L60–75)
- Developers needed to track the installed account’s environment. Test mode sandbox installs used the developer account’s test mode API keys. General sandbox installs required managed sandbox keys, including when responding to their webhooks or events. UI extensions could check `account.isSandbox` in `UserContext`. (L77–87)
- Apps listening for installation events needed sandbox-specific webhooks in the managed sandbox’s Workbench and server-side handling for those endpoints. The guide said applicable sandbox events went only to managed sandbox endpoints. Developers also had to retrieve the signing secret inside the managed sandbox and validate it in their endpoints. (L89–105)
- OAuth apps had separate URLs for live mode, test mode sandboxes and general sandboxes, with distinct links for published installations and external testing. The guide advised using different redirect URIs for sandbox install links to identify the correct key for the authorization code exchange. (L107–111)
- Developers uploaded the new version to the live account, created an external test link from the main account, then opened a new sandbox and used the link in a new browser window to install the app. They performed example actions in that installation sandbox and inspected API logs and webhook events in the managed sandbox’s Workbench. Missing activity warranted checking the sandbox, endpoints and keys. (L53–57, L113–135)
- After validation, developers could submit the version for Marketplace review. Stripe verified sandbox support during review and listed it on the app’s details page. (L58, L137–139)

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-enable-sandbox-support-2026-11-07|stripe-apps/enable-sandbox-support · 2026-11-07]]
