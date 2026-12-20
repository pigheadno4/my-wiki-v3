---
title: "November 2026 managing Connect W-8 and W-9 requests"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/w8-w9-tax-forms/manage"
raw_files:
  - "stripe-connect-w8-w9-tax-forms-manage-2026-11-07.md"
tags: [stripe, connect, tax-reporting, w8, w9]
---

## November 2026 managing Connect W-8 and W-9 requests

After enabling collection, use the [[stripe|Stripe]] Dashboard **Tax forms** page. **Requested** indicates no submission. **Needs attention** means Stripe asked for resubmission after review. A US-account W-9 stays **Submitted** during IRS name and TIN matching or while a mismatch appears in its details. Stripe accepts W-8 forms on submission and does the same for W-9 forms submitted by accounts outside the US. A US-account W-9 becomes **Accepted** after matching clears. Tab counts can lag. [Status and details](../../raw/stripe-connect-w8-w9-tax-forms-manage-2026-11-07.md#L9-L38)

Withdraw open requests through **Manage requests** on the eligible tabs or use a CSV with `connected_account_id` and blank enforcement columns. Withdrawal closes the request immediately and moves the account to **Not requested**. Submitted and accepted forms are unaffected. [Withdrawal scope](../../raw/stripe-connect-w8-w9-tax-forms-manage-2026-11-07.md#L40-L49)

An eligible user can download an individual PDF from **Needs attention**, **Submitted** or **Accepted** with two-step authentication. Live individual downloads prompt for identity verification. PDFs include the full TIN. CSV exports include personal details, including dates of birth for W-8BEN, with controls for showing the TIN's last four digits or masking it. Exports use selected accounts or all filtered forms in the current tab when none are selected. Export creation and file download each require two-step authentication. Stripe might ask for identity verification in live mode. [Single-form download and sensitive fields](../../raw/stripe-connect-w8-w9-tax-forms-manage-2026-11-07.md#L51-L62) · [Export selection and controls](../../raw/stripe-connect-w8-w9-tax-forms-manage-2026-11-07.md#L64-L85)

CSV exports group by form type and split at 100,000 rows per file. PDF ZIPs cover up to 30,000 accounts each, with a cap of one million forms per PDF export. One CSV export and one PDF export can run at a time per mode. Requests or withdrawals do not block an export, but changes may be absent until the job finishes. Export files expire seven days after creation and can include skipped or failed account details. [Export limits and expiry](../../raw/stripe-connect-w8-w9-tax-forms-manage-2026-11-07.md#L78-L88)

The **Exports & imports** view shows jobs by mode and distinguishes validation, progress, completion, partial success and failure. Export jobs skip the **Validating** status used for uploaded CSVs. A failed request or withdrawal job retains changes already applied. Its reports and upload files expire 400 days after start. Requests and withdrawals time out after two hours unfinished, while exports time out after two hours without progress. Stripe sends no job completion email. [Job status, expiry and timeouts](../../raw/stripe-connect-w8-w9-tax-forms-manage-2026-11-07.md#L90-L104)

## Related Pages

- [[source-stripe-connect-enable-w8-w9-tax-forms#Related Pages]]
- [[source-stripe-connect-enable-w8-w9-tax-forms#November 2026 connected account W-8 and W-9 submission]]
- [[stripe-tax-reporting-forms#Related routes]]

## Raw Sources

- [[raw/stripe-connect-w8-w9-tax-forms-manage-2026-11-07|Managing Connect W-8 and W-9 requests, captured 2026-11-07]]
