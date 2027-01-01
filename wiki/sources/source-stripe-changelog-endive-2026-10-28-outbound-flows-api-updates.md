---
title: "Stripe — Adds APIs and capabilities for outbound payments and transfers"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/outbound-flows-api-updates"
raw_files:
  - "stripe-changelog-endive-2026-10-28-outbound-flows-api-updates-2026-12-29.md"
---

## December 29, 2026 · Adds APIs and capabilities for outbound payments and transfers

Stripe’s `2026-10-28.preview` replaces flat Outbound Payment creation-date filters with nested comparisons and changes default ACH submission from same-day to next-day. The release also adds Payout Intents, Recipient Verifications, statement descriptors, payment rail selection and Outbound Payment tracking.

- Replace `created_gt`, `created_gte`, `created_lt` and `created_lte` on Outbound Payment list requests with comparisons inside `created`. Use REST bracket notation such as `created[gte]=2026-10-01T00:00:00Z` or the corresponding nested SDK field.
- To preserve same-day ACH submission, set `to.payout_method_options.bank_account.preferred_network_options.ach.submission` to `same_day`.
- Enable the relevant recipient bank account capabilities and set `payout_method_options` to select a supported rail. The REST table removes `wire` and adds `ach`, `fedwire`, `fps`, `sepa`, `swift` and `rtp`.
- Payout Intents support fee and FX previews, scheduling and confirmation before funds move. Outbound Payment `recipient_verification` supports Confirmation of Payee for UK domestic payouts and Verification of Payee for intra-EU payouts.
- Check the current API version in Workbench, update the SDK or request version and upgrade webhook endpoint versions. Test against the preview, including Connect if used. The language-specific instructions then direct users to upgrade in Workbench and describe a 72-hour rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-outbound-flows-api-updates-2026-12-29|Adds APIs and capabilities for outbound payments and transfers, December 29]] · What’s new L7–19, Why is this a breaking change? L21–25, Impact L27–37, Changes REST API L41–69 and SDK tables L71–241, Upgrade L243–331.

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-outbound-flows-api-updates-2026-12-29|December 29, 2026 · Adds APIs and capabilities for outbound payments and transfers]]

