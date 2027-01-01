---
title: "Stripe — Updates the Vaulted bank account credentials and Payout Methods v2 APIs"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/vaulted-bank-account-credentials-payout-methods-apis"
raw_files:
  - "stripe-changelog-endive-2026-10-28-vaulted-bank-account-credentials-payout-methods-apis-2026-12-29.md"
---

## December 29, 2026 · Updates the Vaulted bank account credentials and Payout Methods v2 APIs

Stripe’s `2026-10-28.preview` release changes `verification_status` for listing US bank accounts from a string to an enum. REST requests still send strings, but invalid values return `invalid_fields` instead of `invalid_verification_status`.

- Check US bank account list filters against `awaiting_verification`, `unverified`, `verification_failed` and `verified`. Update handlers that depend on the old error code. Removing `futsu` and `toza` requires no integration changes because GB bank account creation never accepted them.
- The new US and GB vault `unarchive` endpoints support native v2 credentials with `archive` set to `true`. Projected credentials return `controlled_by_alternate_resource`. Previously, unarchiving required the Payout Methods endpoint.
- `OutboundSetupIntent.payout_method` becomes optional. Omitting all creation parameters produces an intent with status `requires_payout_method`.
- Check the current version in Workbench, upgrade the SDK or set `Stripe-Version: 2026-10-28.preview` without an SDK, upgrade webhook endpoint versions and test the integration, including Connect if used. The language-specific instructions call for the latest SDK and a Workbench upgrade after testing, with 72 hours to roll back.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-vaulted-bank-account-credentials-payout-methods-apis-2026-12-29|Updates the Vaulted bank account credentials and Payout Methods v2 APIs, December 29]] · What’s new, L9–17. Why is this a breaking change?, L19–23. Impact, L25–29. Changes, REST API L33–54 and SDK tables L56–162. Upgrade, REST API L166–175 and language-specific instructions L177–252.

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-vaulted-bank-account-credentials-payout-methods-apis-2026-12-29|December 29, 2026 · Updates the Vaulted bank account credentials and Payout Methods v2 APIs]]

