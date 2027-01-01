---
title: "November 2026 Connect W-8 and W-9 dashboard collection"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/enable-w8-w9-tax-forms"
raw_files:
  - "stripe-connect-w8-w9-tax-forms-connected-accounts-2026-12-29.md"
  - "stripe-connect-w8-w9-tax-forms-2026-12-29.md"
  - "stripe-connect-enable-w8-w9-tax-forms-2026-12-29.md"
  - "stripe-connect-w8-w9-tax-forms-2026-11-07.md"
  - "stripe-connect-w8-w9-tax-forms-connected-accounts-2026-11-07.md"
  - "stripe-connect-enable-w8-w9-tax-forms-2026-11-07.md"
tags: [stripe, connect, tax-reporting, w8, w9, dashboard]
---

## December 29, 2026 · How connected accounts submit W-8 and W-9 forms

A platform’s W-8 or W-9 request creates a requirement on the connected account. Embedded Account onboarding lets the account defer tax certification unless the platform restricts collection to `us_w8_or_w9_tax_form` using `requirements.only`, which prevents skipping.

- The platform must notify the account directly about the request, its purpose and where to complete it. Accounts with Express Dashboard access use **Tax forms**. For Stripe-hosted onboarding, send an Account Link. The embedded Notification banner prompts completion and Account management supports certification updates.
- US persons complete W-9 and others complete W-8. A platform-required form type is preselected and disables the alternative. For a standard W-8, individuals complete W-8BEN and entities complete W-8BEN-E. The treaty claim question defaults to **Yes**. Claimants select the income type, treaty country and rate.
- Review and correct prefilled details. Stripe leaves the W-9 TIN blank but uses the account’s TIN if omitted. Name, TIN, entity type, country and address must match the account. A W-8 cannot list the US as the country or include a US permanent or mailing address. Certify under penalties of perjury and sign electronically. Individuals must use the exact legal name on the form. Only accounts with Express Dashboard access receive the signed-form link by email after live submission.
- Submission satisfies a W-8 request or a W-9 request for an account outside the US. A US account’s W-9 requires an IRS name and TIN match. A mismatch leaves it **Submitted** with **Name and tax ID need review**. Correct the account first, then update the form. Missing the configured limit can pause payouts or both payouts and payments even while a US W-9 is **Submitted**.
- A Stripe correction request changes the form to **Needs attention** and requires resubmission. Updating a submitted or accepted form creates a new request and triggers verification again. The account can update its form up to five times in 24 hours.

November 7, 2026 described the hosted and embedded onboarding summaries and showed how to filter embedded collection to the requested form (lines 20–37). December 29, 2026 identifies **Missing tax details** in hosted onboarding and describes embedded **Tax certification** before the summary, **Skip for now** and the exception that prevents skipping when collection is restricted to the form. The filtering example is unchanged (lines 20–37). November asked about US-person status generally and listed the treaty claim inputs (lines 43–45). December specifies the questions by business type, documents the standard W-8 treaty question’s **Yes** default and links to income-type configuration (lines 43–45). These details clarify how to guide accounts without establishing a rollout or a change to verification and enforcement (both dates, lines 52–65).

Evidence — [[raw/stripe-connect-w8-w9-tax-forms-connected-accounts-2026-12-29|How connected accounts submit W-8 and W-9 forms, December 29]] · December 29, 2026 lines 9–24 for notice and submission channels, 26–37 for the embedded restriction and example, 39–50 for form selection, certification and email, and 52–65 for verification, enforcement and updates.

## December 29, 2026 · W-8 and W-9 tax forms

US platforms in the private preview can request W-8 and W-9 forms through the Dashboard from eligible connected accounts. Full Stripe Dashboard access rules out a request even when the platform pays the account’s fees or is responsible for its negative balances.

- Stripe 1099 reporting is optional. Eligible accounts can use Express Dashboard, Stripe-hosted onboarding or the Account onboarding, Account management or Notification banner embedded components. Closed accounts and accounts that pay fees directly to Stripe are excluded.
- Platform Administrators and Super Administrators can enable collection, change settings and request or withdraw forms. Tax Analysts can also view jobs, download reports and submitted forms, and export forms. Stripe charges for live submissions and displays pricing before enablement.
- US persons certify their name and TIN on a W-9, which does not expire. Foreign individuals must be at least 16 to submit W-8BEN. Foreign entities use W-8BEN-E, but partnerships, trusts, governments and tax-exempt organizations must claim treaty benefits to submit it. Collect W-8ECI, W-8EXP and W-8IMY outside Stripe. A W-8 remains valid through the end of the third calendar year after signing.
- The connected account reviews, corrects and electronically signs the prefilled form. Stripe verifies the information. Missing the configured submission limit pauses payouts and may also pause payments. Submission lifts the pause, with an additional IRS name and TIN match required for a US connected account’s W-9.

November 7, 2026 listed Express Dashboard, hosted onboarding and embedded component onboarding as examples and excluded accounts with full Dashboard access (lines 26–38). December 29, 2026 names Account onboarding, Account management and Notification banner, links to guidance on where forms appear and expressly preserves the full Dashboard exclusion when the platform pays fees or bears responsibility for negative balances (lines 26–43). These edits clarify screening and where to look for submission guidance. They do not establish newly eligible accounts or a rollout.

Evidence — [[raw/stripe-connect-w8-w9-tax-forms-2026-12-29|W-8 and W-9 tax forms, December 29]] · December 29, 2026 lines 7–24 for preview scope and form restrictions, 26–43 for eligibility, 45–55 for verification, enforcement and pricing, and 57–67 for Dashboard permissions.

## December 29, 2026 · Enable W-8 and W-9 collection

Enabling W-8 and W-9 collection in the Stripe Connect Dashboard does not request forms from existing connected accounts. A platform Administrator or Super Administrator needs at least one eligible connected account and must complete setup separately in live mode and each sandbox.

- Collection cannot be disabled. **New accounts only** requests forms automatically from newly added eligible accounts. **No accounts** stops automatic requests. By default, requesting a form immediately pauses payouts. Enforcement changes affect future requests only, and only **Immediately** applies in a sandbox.
- For existing accounts, select accounts, leave all unselected to request up to 10,000 matching the filters, import a CSV, or send an individual verification request with its own settings. A standard W-8 requires at least one income type. To claim a reduced treaty rate, the connected account selects one offered income type and its country of tax residence. Only countries with a US income tax treaty appear. No income type covers services or other income. Stripe records the claim without withholding tax or applying the rate.

> [!warning] Contradiction
> The Dashboard volume rule says payment volume must exceed the limit, while the CSV rule says it must reach the limit. Both count total volume, including payments before the request. The guide leaves enforcement at exact equality unresolved (lines 51, 60 and 144).

November 7, 2026 described selection or CSV for existing accounts and required at least one income type for a standard W-8 (lines 26, 58 and 64–82). December 29, 2026 retains that requirement, explains treaty claims and adds instructions for filtered requests, individual overrides and an optional CSV template (lines 26, 58–82, 86, 106–128 and 146). The CSV format checks remain unchanged (November lines 152–153, December line 193).

Evidence — [[raw/stripe-connect-enable-w8-w9-tax-forms-2026-12-29|Enable W-8 and W-9 collection, December 29]] · December 29, 2026 lines 9–60 for setup and enforcement, 62–82 for W-8 income types, 84–128 for Dashboard requests and 130–215 for CSV validation and results.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

## November 2026 connected account W-8 and W-9 submission

Requesting a W-8 or W-9 adds a connected-account requirement. The platform should tell the account what is needed, why and where to submit it. The guide lists Express **Tax forms**, hosted onboarding through an Account Link, and embedded Account onboarding, Notification banner and Account management with different display roles. In embedded onboarding the example sets `fields: 'currently_due'` with `requirements.only: ['us_w8_or_w9_tax_form']` to show just the requested form. [Request notice and account-facing channels](../../raw/stripe-connect-w8-w9-tax-forms-connected-accounts-2026-11-07.md#L9-L37)

The connected account answers whether it is a US person for federal tax purposes. US persons complete W-9 and other accounts W-8. If the platform specifies the form type, the other selection is disabled. For standard W-8, an individual uses W-8BEN and an entity uses W-8BEN-E. For a reduced treaty withholding claim, choose the treaty country, income type and rate. Review prefilled details. Stripe can use the existing W-9 TIN if omitted, but leaves it unprefilled. Name, TIN, entity type, country and address must match the account details. W-8 cannot contain a US country or a US permanent or mailing address. Certify under penalties of perjury and sign electronically, using the exact legal name on the form for individuals. Stripe emails the signed-form link after live submissions from Express Dashboard accounts. [Form inputs, certification and email](../../raw/stripe-connect-w8-w9-tax-forms-connected-accounts-2026-11-07.md#L39-L50)

Stripe accepts a W-8 on submission, which satisfies the request. It also accepts a W-9 on submission when the connected account is outside the US, which satisfies that request. A W-9 from a US connected account satisfies the request only after Stripe matches the account name and TIN against IRS records. A mismatch keeps the form **Submitted** with **Name and tax ID need review**. Update the account details before updating the form. A requested correction changes the form to **Needs attention** and requires resubmission. Configured enforcement can pause payouts, or both payouts and payments, before a US W-9 clears matching even if already **Submitted**. Updating a submitted or accepted form creates a new request and triggers verification again, with up to five updates in 24 hours. The [[source-stripe-api-accounts-update#November 2026 Connect W-8 and W-9 requirements guide|Accounts v1 form request]] has separate API scope. [Verification, enforcement and updates](../../raw/stripe-connect-w8-w9-tax-forms-connected-accounts-2026-11-07.md#L52-L69)

## Related Pages

- [[source-stripe-api-accounts-update#November 2026 Connect W-8 and W-9 requirements guide]] — Separate Accounts v1 request and requirements scope.
- [[stripe-tax-reporting-forms#Related routes]] — Tax reporting guides and filing routes.

- [[source-stripe-connect-w8-w9-tax-forms-manage#November 2026 managing Connect W-8 and W-9 requests]] — W-8 and W-9 request states, withdrawal, export and job constraints.

## Raw Sources

- [[raw/stripe-connect-w8-w9-tax-forms-connected-accounts-2026-12-29|December 29, 2026 · How connected accounts submit W-8 and W-9 forms]]

- [[raw/stripe-connect-w8-w9-tax-forms-2026-12-29|December 29, 2026 · W-8 and W-9 tax forms]]

- [[raw/stripe-connect-enable-w8-w9-tax-forms-2026-12-29|December 29, 2026 · Enable W-8 and W-9 collection]]

- [[raw/stripe-connect-enable-w8-w9-tax-forms-2026-11-07|Connect Dashboard W-8 and W-9 collection, captured 2026-11-07]]
- [[raw/stripe-connect-w8-w9-tax-forms-2026-11-07|Connect W-8 and W-9 collection eligibility and forms, captured 2026-11-07]]
- [[raw/stripe-connect-w8-w9-tax-forms-connected-accounts-2026-11-07|Connected account W-8 and W-9 submission, captured 2026-11-07]]
