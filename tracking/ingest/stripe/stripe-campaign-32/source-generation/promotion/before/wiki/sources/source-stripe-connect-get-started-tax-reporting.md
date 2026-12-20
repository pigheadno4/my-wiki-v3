---
title: "November 2026 Connect tax reporting setup"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/get-started-tax-reporting"
raw_files:
  - "stripe-connect-get-started-tax-reporting-2026-11-07.md"
tags: [stripe, connect, tax-reporting]
---

## November 2026 Connect tax reporting setup

This [[stripe|Stripe]] guide documents the platform Dashboard setup for tax year 2026. Tax Analysts and Administrators can access all tax features. The account owner or a team Administrator can configure tax-form defaults.

### Setup, outreach and filing window

- Configure tax settings for 2026 even if the platform used the product before. Choose the default form type, calculation method, filer type and transaction types, confirm payer information, add applicable state IDs and set delivery preferences. Review forms missing a payee name, address or TIN.
- The capture schedules outreach beginning in the week of November 3 and says Stripe waits seven days after enablement. January 4 is the recommended last day to enable outreach. January 15 is the last possible automated send date. Setup tells platforms planning e-delivery to enable both e-delivery and outreach; the calendar prose describes outreach if opted into e-delivery or outreach. See the separate e-delivery guide for interface and invitation conditions.
- The checklist calls January 12 tentative as the first e-filing day. Later filing prose gives January 12 without that qualifier. January 22 is the recommended latest filing day for the listed February 1 postmark deadline. February 12 is the listed last day for automatic identity updates onto the tax year's unfiled drafts.
- **File** selects `Ready` and `Ready!` forms. Filing a `Needs attention` form as-is requires an explicit filing-requirement update. If e-delivery is enabled but the payee has not consented when the platform files, the guide describes postal fallback to the address on the form.

### Dashboard status and follow-up

- Overall, federal and state filing status are separate Dashboard views. `Filing` means queued, `Filed` means transmitted and awaiting acceptance, and `Accepted` or `Rejected` records the authority's outcome. `Exported` means the platform must download the export and submit it manually to the appropriate state. The capture states a 60-day window from initial submission to file corrected forms with the IRS in its rejection guidance.
- TIN status is separate. In the Tax Form Editor, `Mismatch` or `Missing` calls for corrected payee details. If filing as-is, the guide says to set **Required even if incomplete**. `Overwritten` and `Provided` can still be filed, with the guide directing platforms to verify those name/TIN combinations.
- Delivery status tracks a separate payee workflow. For example, `Delivering` indicates sent and awaiting receipt, while `Delivered` reflects successful delivery. Pre-filing confirmation and paperless consent also have separate filters. These are dated Dashboard workflow descriptions.

## Related Pages

- [[stripe-tax-reporting-forms#Form states and filing fields]]
- [[source-stripe-api-tax-reporting-forms-object#Form state and direct filing]]
- [[source-stripe-connect-file-tax-forms#November 2026 Connect tax form filing]]
- [[source-stripe-connect-express-dashboard-taxes#November 2026 Express Dashboard tax form e-delivery]]
- [[source-stripe-connect-calculation-methods#November 2026 Connect 1099 calculation and reconciliation]]

## Raw Sources

- [[raw/stripe-connect-get-started-tax-reporting-2026-11-07|Get started with tax reporting]]
