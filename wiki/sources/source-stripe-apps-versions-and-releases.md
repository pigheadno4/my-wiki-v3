---
title: "Stripe — Managing app versions and releases"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/versions-and-releases"
raw_files:
  - "stripe-stripe-apps-versions-and-releases-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 Stripe Apps guide distinguished uploaded versions from releases published in live mode to the developer’s own account or the Stripe App Marketplace. It covered sandbox testing, Marketplace review, release ordering and user reauthorization.

## Key takeaways and detail locators

- Developers changed `version` in the app manifest and uploaded the new version. Stripe recommended an established convention such as semantic versioning but did not enforce a versioning scheme. (L13–20)
- Before release, private app developers could select **Install** or **Change version** on the Dashboard’s **Versions** tab and verify the installed sandbox version under **Details**. Public app developers updated the external test version. (L22–33)
- Developers created a live release from **App Details**. Marketplace listing required App Review. The guide described automatic upgrades to the latest release after review, with an exception for permission scope changes. (L15, L37–46)
- Releases could only move forward. Creation order determined which versions could follow the live version. In the guide’s example, `2.0.0` uploaded before `1.0.0` was unavailable for a subsequent release despite its higher number. (L50–52)
- To remove a listing or correct accidental changes, developers had to bump the version and create a new release. To remove an app or release from Stripe, they had to contact Stripe under the App Marketplace Agreement’s “Takedowns” section. (L48–54)
- When permissions changed, Stripe notified users by email and in their Dashboards. Users had to reauthorize the app by approving new permissions. An action attempted without the required permissions returned an “invalid request” error. (L58–62)

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-versions-and-releases-2026-11-07|stripe-apps/versions-and-releases · 2026-11-07]]
