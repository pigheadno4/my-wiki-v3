---
title: "November 2026 Connect W-8 and W-9 dashboard collection"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/enable-w8-w9-tax-forms"
raw_files:
  - "stripe-connect-enable-w8-w9-tax-forms-2026-11-07.md"
tags: [stripe, connect, tax-reporting, w8, w9, dashboard]
---

## November 2026 Connect W-8 and W-9 dashboard collection

The November 7, 2026 [[stripe|Stripe]] guide describes Dashboard collection of W-8 and W-9 forms. An Administrator or Super Administrator needs at least one eligible connected account. Complete setup separately in live mode and every sandbox. Abandoned setup is discarded. Once enabled, collection cannot be disabled, but **No accounts** stops automatic requests to new accounts. Existing accounts need a separate request via selection or CSV. The guide gives a separate eligibility reference (raw lines 9–41 and 62–82).

### Enforcement settings

The documented default pauses payouts as soon as a form is requested. Other configurations can pause payouts and payments and use a time or cumulative volume limit. Changes apply to future requests only. Volume includes payments before the request. Sandbox enforcement is limited to **Immediately**. The Standard W-8 option requires at least one income type, while Substitute has a separate scope (raw lines 25–26 and 42–72).

### CSV validation and requests

Use a UTF-8 CSV up to 2 MB and 10,000 unique connected accounts. Universal enforcement uses `connected_account_id` only. Per-account enforcement can use `payouts` or `payouts_and_payments` with one of time (0–365 days, with 0 immediate) or volume (USD 0.01 to one trillion, up to two decimals). Leave all three enforcement fields blank to use the configured setting. The Dashboard volume rule says **exceeds**, while the CSV column says **reaches**. The capture does not settle behavior at an exact threshold (raw lines 46–60, 84–98 and 145–162).

Stripe validates the whole file before requesting any forms. Duplicate account IDs with the same settings are filtered out and conflicting settings invalidate the file. A valid job produces a result by account: `changed`, `skipped` or `failed`. The report supports retrying failed accounts only, and the guide lists stopping after 50 consecutive failures. Dashboard selection skips existing forms or open requests and reports ineligible accounts. The guide supplies no observed form request, enforcement or filing result (raw lines 74–82 and 100–178).

## Related Pages

- [[source-stripe-api-accounts-update#November 2026 Connect W-8 and W-9 requirements guide]] — Separate Accounts v1 request and requirements scope.
- [[stripe-tax-reporting-forms#Related routes]] — Tax reporting guides and filing routes.

## Raw Sources

- [[raw/stripe-connect-enable-w8-w9-tax-forms-2026-11-07|Connect Dashboard W-8 and W-9 collection, captured 2026-11-07]]
