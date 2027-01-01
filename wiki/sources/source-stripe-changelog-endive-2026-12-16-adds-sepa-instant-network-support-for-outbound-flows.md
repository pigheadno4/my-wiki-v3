---
title: "Stripe — Adds SEPA instant network support for Global Payouts"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/adds-sepa-instant-network-support-for-outbound-flows"
raw_files:
  - "stripe-changelog-endive-2026-12-16-adds-sepa-instant-network-support-for-outbound-flows-2026-12-29.md"
---

## December 29, 2026 · Adds SEPA instant network support for Global Payouts

Stripe’s `2026-12-16.preview` release documents SEPA Instant as a preferred network when creating a Global Payouts `OutboundTransfer` or `OutboundPaymentQuote`. Quote estimates can include SEPA Instant network fees.

Integrations already sending EUR transfers to eligible bank accounts can request `sepa_instant` in `to.payout_method_options.bank_account.preferred_networks` for near-real-time transfers. To estimate payout fees before sending, request the same preference on an `OutboundPaymentQuote` and check `estimated_fees[].network_fee_details.network`.

For the preview, upgrade to the corresponding SDK version or include `Stripe-Version: 2026-12-16.preview` in direct API requests. Upgrade webhook endpoint versions and test the integration, including Connect if used. The change tables identify Ruby and .NET as unaffected, although the upgrade instructions list preview SDK versions for both.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-adds-sepa-instant-network-support-for-outbound-flows-2026-12-29|Adds SEPA instant network support for Global Payouts, December 29]] · What’s new and Impact (lines 7–17), Changes → REST API (lines 21–25), SDK changes (lines 27–63), Upgrade (lines 65–153).

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-adds-sepa-instant-network-support-for-outbound-flows-2026-12-29|December 29, 2026 · Adds SEPA instant network support for Global Payouts]]

