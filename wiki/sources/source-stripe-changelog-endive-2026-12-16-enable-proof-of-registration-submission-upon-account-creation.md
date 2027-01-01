---
title: "Stripe — Adds support for proof of registration when creating v1 Accounts"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-connect-accounts]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/enable-proof-of-registration-submission-upon-account-creation"
raw_files:
  - "stripe-changelog-endive-2026-12-16-enable-proof-of-registration-submission-upon-account-creation-2026-12-29.md"
---

## December 29, 2026 · Adds support for proof of registration when creating v1 Accounts

Stripe’s `2026-12-16.endive` release note documents how Connect platforms can submit proof of registration when creating a v1 connected `Account`. Providing a signer still requires a separate account update.

Upload the document before creating the `Account` and pass its `File` ID in `documents.proof_of_registration.files` in the creation request. Omit `documents.proof_of_registration.signer.person` because the `Person` does not yet exist. To adopt this API version, upgrade to the corresponding SDK or send `Stripe-Version: 2026-12-16.endive` on direct requests. Upgrade webhook endpoint versions and test the integration, including Connect.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-enable-proof-of-registration-submission-upon-account-creation-2026-12-29|Adds support for proof of registration when creating v1 Accounts, December 29]] · What’s new, lines 9–11. Impact, lines 15–17. Changes, lines 21–67. Upgrade, lines 69–157.

## Related

[[stripe]] · [[stripe-connect-accounts]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-enable-proof-of-registration-submission-upon-account-creation-2026-12-29|December 29, 2026 · Adds support for proof of registration when creating v1 Accounts]]

