---
title: "Stripe Terminal: Apps on Devices — Deploy Your App with the API"
type: source
date_ingested: 2026-05-01
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/apps-on-devices/deploy-with-api"
raw_files:
  - "stripe-terminal-features-apps-on-devices-deploy-with-api-2026-11-07.md"
  - "stripe-terminal-apps-on-devices-deploy-api-2025.md"
tags: [stripe, stripe-terminal, apps-on-devices, deploy, api, private-preview]
date_updated: 2026-12-22
---

## November 2026 · terminal/features/apps-on-devices/deploy-with-api

The November 7, 2026 guide described how to deploy an approved Android app to Terminal devices using the Apps on Devices API. The API was in private preview, and Stripe directed interested users to contact Stripe Support for an eligibility assessment (L15).

- After review and approval, Stripe notified the developer by email and sent the `terminal.device_asset_version.app_review_approved` event. Developers could then deploy the app or configure a webhook to listen for that event and trigger deployment automatically (L9).
- To deploy the app, developers created a device deploy group and associated it with a location (L13).
- During deployment, the device downloaded the app immediately and rebooted to install it. Devices rebooted every 24 hours to apply updates automatically. Users could manually reboot a device to check for and apply updates immediately (L11).

See [[stripe-terminal-apps-on-devices]].

- [[stripe]]

## Summary

API-based deployment of Apps on Devices APKs is in **private preview** (contact Stripe Support for access). Deploy by creating device deploy groups and associating them with locations. Same deployment behavior as Dashboard deploy: app sent immediately, device reboots to install, auto-reboots every 24h.

- [[source-stripe-api-terminal-readers-object#May 2026 Dahlia Terminal Verifone third-party reader types]] — 2026-05-27.dahlia reference. Dated Verifone reader, configuration and device app scopes.

## Raw Sources

- [[raw/stripe-terminal-features-apps-on-devices-deploy-with-api-2026-11-07|terminal/features/apps-on-devices/deploy-with-api · 2026-11-07]]

- [[stripe-terminal-apps-on-devices-deploy-api-2025]] — verbatim webpage content

## Related raw API references

- [[raw/stripe-terminal-features-apps-on-devices-changelog-2026-11-07|terminal/features/apps-on-devices/changelog · 2026-11-07]] — Stripe Terminal Apps on Devices API changelog for the private preview
