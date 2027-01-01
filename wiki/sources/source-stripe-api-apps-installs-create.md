---
title: "Stripe — Create a Stripe App install"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/apps/installs/create"
raw_files:
  - "stripe-api-apps-installs-create-2026-12-29.md"
  - "stripe-api-apps-installs-create-2026-11-07.md"
tags: [stripe, stripe-apps, app-installs, connect, oauth, pkce]
---

## December 29, 2026 · Create an app install

`POST /v1/apps/installs` creates an app install for the required `app` ID. An embedding platform can install or reinstall an app on a connected account through `Stripe-Account` once the app developer approves the platform’s request to embed that app and the platform accepts the Embedding Platform Terms and Conditions in the Dashboard.

An app developer can install or reinstall its own app on a connected account through `Stripe-Account`. The guide directs public and testing installs to the Dashboard and limits the API’s default `public` channel to app developers and embedding platforms.

An account installing its own private app uses its own key and must match `private_test` or `private_live` to the key’s mode. Stripe installs the newest completed upload or returns the existing install if that version is already installed with nothing pending.

On 2026-11-07, line 7 required the app developer to approve the platform’s request to embed that app. On 2026-12-29, line 7 also requires the platform to accept the Embedding Platform Terms and Conditions in the Dashboard. The example updates `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` and adds a trailing colon to the curl credential (both captures, lines 13–14). The documented parameters and return description are unchanged (both captures, lines 59–87).

Evidence — [[raw/stripe-api-apps-installs-create-2026-12-29|Create an app install, December 29]] · Lines 7–17 cover installation routes and the connected-account request, lines 20–57 show the sample response, and lines 59–87 cover channels, OAuth PKCE and the return value.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe's November 7, 2026 reference documents `POST /v1/apps/installs`, with the app ID required in `app`. An account installs its own private app using its own API key. The introductory text routes public and testing installs to the Dashboard and separately describes an app developer installing or reinstalling its app on a connected account through `Stripe-Account`. An embedding platform can use the connected-account route once the developer approves its request to embed that app (raw lines 5–17 and 59–65).

## Channel and private-app behavior

The `channel` parameter defaults to `public`, which the API parameter description limits to app developers and embedding platforms. The `testing` enum denotes a pre-release app for external testing. For a self-install of a private app, set `private_test` or `private_live` to match the API key's mode. A private install uses the newest completed upload. If that version is already installed with nothing pending, creation returns the existing install (raw lines 7 and 64–77).

## PKCE and response

The optional OAuth `code_challenge` is used to issue the returned install's `auth_code`. It applies to app-developer and embedding-platform installs and is ignored for a self-install of a private app. The challenge is 43–128 characters and allows letters, numbers, `-`, `.`, `_`, and `~`. When supplying it, set `code_challenge_method` to `S256` (raw lines 79–83).

The operation returns an app install. The illustrative connected-account request uses `channel=public` and `Stripe-Version: 2026-10-28.endive`. Its sample response has `status: installing` and `livemode: false` (raw lines 11–55 and 85–87). See [[source-stripe-api-apps-installs]] for the lifecycle operation map and events.

## Related Pages

- [[stripe]]
- [[stripe-apps]]
- [[source-github-stripe-apps]] — app manifest and UI-extension evidence

## Related raw API references

- [[raw/stripe-api-apps-installs-object-2026-11-07|App Install object]]
- [[raw/stripe-api-apps-installs-update-2026-11-07|Update an app install]]

## Raw Sources

- [[raw/stripe-api-apps-installs-create-2026-12-29|December 29, 2026 · Create an app install]]

- [[raw/stripe-api-apps-installs-create-2026-11-07|Create an app install API reference, captured 2026-11-07]]
