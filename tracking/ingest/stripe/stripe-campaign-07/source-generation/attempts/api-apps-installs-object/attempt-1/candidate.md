---
title: "Stripe — The App Install object"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/apps/installs/object"
raw_files:
  - "stripe-api-apps-installs-object-2026-11-07.md"
tags: [stripe, stripe-apps, app-installs, authorization, oauth, api-v1]
---

## Summary

The November 7, 2026 Stripe object reference defines `apps.install`. The `account` and `app` fields identify the installing account and installed app. `created_by` identifies the embedding platform if applicable, and `auth_code` is the nullable authorization code for an OAuth app install (raw lines 46–64 and 90–94).

## Granted access and pending authorization

For permissions, Content Security Policy entries, and endpoint URLs, the `*_granted` fields contain the installer-authorized values. The matching `*_pending` fields contain requests from the latest app version that the installer has yet to authorize. `approval_required` says whether the installer must authorize pending access. Stripe says that this flag stays false for private apps and that creating or reauthorizing a private install through the API installs the newest completed upload and grants its permissions (raw lines 60–61 and 84–109).

## Status and distribution

The object status distinguishes `installing`, `installed`, `install_failed`, `uninstalling`, and `uninstall_failed`. An installed app can be used while some access remains pending. A failed install cannot be used. The object also reports live or test mode independently of distribution channel. Its `review` channel denotes an app installed by Stripe for review. Use the separate create or list reference for accepted request parameters. See raw lines 66–82 and 102–127 for the response enum definitions (example payload at lines 9–44).

## Related Pages

- [[stripe]]
- [[stripe-apps]]
- [[source-stripe-api-apps-installs]] — lifecycle operations and event overview
- [[source-stripe-api-apps-installs-create]] and [[source-stripe-api-apps-installs-list]] — request fields and caller scope

## Raw Sources

- [[raw/stripe-api-apps-installs-object-2026-11-07|App Install object reference, captured 2026-11-07]]
