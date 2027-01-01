---
title: "November 2026 Connect W-8 and W-9 dashboard collection"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/enable-w8-w9-tax-forms"
raw_files:
  - "stripe-connect-w8-w9-tax-forms-2026-11-07.md"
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

## November 2026 Connect W-8 and W-9 collection eligibility and forms

The guide describes private-preview Dashboard collection for US businesses. Using Stripe’s 1099 reporting product is optional. Eligible accounts can include Express Dashboard, hosted onboarding and embedded onboarding accounts. Accounts with full Dashboard access, accounts paying Stripe fees directly and closed accounts are excluded. The [[source-stripe-api-accounts-update#November 2026 Connect W-8 and W-9 requirements guide|Accounts v1 private-preview route]] separately covers per-account API requests and enforcement. [Preview scope](../../raw/stripe-connect-w8-w9-tax-forms-2026-11-07.md#L5-L13) · [Connected-account eligibility](../../raw/stripe-connect-w8-w9-tax-forms-2026-11-07.md#L26-L38)

A W-9 certifies a US person's name and TIN. The guide says it does not expire. A foreign individual uses W-8BEN and must be at least 16. A non-US entity uses W-8BEN-E in this collection flow. Partnerships, trusts, governments and tax-exempt organizations can submit W-8BEN-E only when claiming treaty benefits. Stripe does not collect W-8ECI, W-8EXP or W-8IMY. The W-8 expires at the end of the third calendar year after signature. [Form and validity rules](../../raw/stripe-connect-w8-w9-tax-forms-2026-11-07.md#L13-L24)

Stripe prefills the forms, and the connected account reviews, corrects and signs before verification. A missed request limit pauses payouts and can also pause payments according to the configured enforcement. Submission lifts the pause when the request is satisfied. A US-account W-9 additionally needs an IRS name and TIN match. Stripe charges for live submissions and shows pricing before enablement. Administrators and Super Administrators can configure collection and request or withdraw forms. Tax Analysts can also view the page and jobs, download job reports or submitted forms, and export or download files. [Submission and enforcement](../../raw/stripe-connect-w8-w9-tax-forms-2026-11-07.md#L40-L50) · [Dashboard operations and roles](../../raw/stripe-connect-w8-w9-tax-forms-2026-11-07.md#L52-L62)

## Related Pages

- [[source-stripe-api-accounts-update#November 2026 Connect W-8 and W-9 requirements guide]] — Separate Accounts v1 request and requirements scope.
- [[stripe-tax-reporting-forms#Related routes]] — Tax reporting guides and filing routes.

## Raw Sources

- [[raw/stripe-connect-enable-w8-w9-tax-forms-2026-11-07|Connect Dashboard W-8 and W-9 collection, captured 2026-11-07]]
- [[raw/stripe-connect-w8-w9-tax-forms-2026-11-07|Connect W-8 and W-9 collection eligibility and forms, captured 2026-11-07]]
