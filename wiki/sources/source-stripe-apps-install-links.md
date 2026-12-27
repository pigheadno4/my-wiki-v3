---
title: "Stripe — Using install links for public apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/install-links"
raw_files:
  - "stripe-stripe-apps-install-links-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 guide described how users could install public Stripe Apps outside the Stripe App Marketplace, select an account, accept permissions and return to the developer’s site. It covered redirect configuration, external testing, recommended callback verification and subsequent server-side requests on behalf of the installing account.

## Key takeaways and detail locators

- Developers had to specify all redirect URLs in app settings and upload a new version after configuring `allowed_redirect_uris`. External testing could use that version before review. The guide directed developers to replace testing values with production values, publish a new version and copy the install link from Settings. (L25–50, L55–60)
- A supplied `redirect_uri` had to exactly match a configured redirect and use HTTPS in live mode. (L67, L187)

> [!warning] Contradiction
> The setup instructions, manifest example and redirect description used `allowed_redirect_uris`, while the URL parameter table named `redirect_uris`. The guide did not reconcile these field names. (L25–27, L38–40, L67, L187)

- Successful redirects included the initiating `user_id`, installing `account_id`, `install_signature` and `state` if supplied. Both test mode sandbox and general sandbox installs appended `livemode=false`. The live mode example omitted that parameter. (L69–89)
- Cancellation returned an error redirect with `error=access_denied` in the example. (L91–97)

> [!warning] Contradiction
> Immediately after the cancellation example, the guide said the user was connected and instructed the developer to store `account_id`. The example contained no account ID, and the guide did not explain that transition. The cancellation redirect did not establish a successful installation. (L93–99)

- For CSRF protection, Stripe recommended an optional unique, unguessable `state` value. The developer was to save it and compare it with the unchanged value returned after installation. (L59, L188–194)
- Stripe also recommended backend verification of `install_signature` to check that the user was authorized to install the app for the returned account. The guide restricted access to the signing secret to Stripe internally and the app backend. It specified the payload order `state`, `user_id`, `account_id`. The prose included `state` only when supplied, while the Ruby example always serialized a `state` field. The guide did not explain how to serialize an omitted value. (L101–112, L127–147)
- After verification, the guide illustrated server-side requests using the platform’s secret API key and the installing account’s ID in `Stripe-Account`. It described the header as implicit when the request URL included the account ID. (L155–177)
- The guide identified `account.application.deauthorized` as the event to watch through webhooks for server cleanup when a user disconnected the app. (L196–198)

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-install-links-2026-11-07|stripe-apps/install-links · 2026-11-07]]
