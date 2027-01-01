---
title: "Stripe — Apps overview and distribution options"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps"
raw_files:
  - "stripe-stripe-apps-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 Stripe Apps overview described a developer platform for integrating third-party services, automating workflows and building custom Dashboard interfaces. It distinguished private distribution from publication on the global Stripe Apps Marketplace.

## Key takeaways and detail locators

- Apps could authenticate users for third-party services, listen for events or automate workflows. Developers could also design interfaces that operated in the Stripe Dashboard (lines 7–11).
- The distribution section linked to separate guides for uploading an app for private use and publishing it for discovery by any Marketplace user. It also linked to versioning, testing and promotion guides (lines 39–51).
- The overview directed developers to getting-started and development guides (lines 12–37), migration guides for Connect extensions and plugins (lines 53–57), and references for the manifest, CLI, Extension SDK, permissions, viewports and components (lines 59–71).
- For new app components and capabilities, the page invited users to request private preview access by email. The example sent a POST to `https://docs.stripe.com/preview/register` with an email address and the preview identifier `stripe_apps_private_preview` in the JSON body. Submitting the request did not establish that access had been granted (lines 73–82).

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-2026-11-07|stripe-apps · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-stripe-apps-full-stack-app-example-2026-11-07|stripe-apps/full-stack-app-example · 2026-11-07]] — Full-stack app example — Build a Stripe app with both a user interface and back-end functionality.
  - Platform key `?app-auth-type=platform` (uncollected)
  - OAuth 2.0 `?app-auth-type=oauth` (uncollected)
  - Restricted API key (RAK) `?app-auth-type=rak` (uncollected)

- [[raw/stripe-stripe-apps-common-use-cases-2026-11-07|stripe-apps/common-use-cases · 2026-11-07]] — Stripe Apps guides for back-end, front-end and full-stack apps, covering platform key, OAuth or Restricted API key authentication and public or private distribution.
