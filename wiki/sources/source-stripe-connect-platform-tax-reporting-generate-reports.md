---
title: "Non-US platform tax report generation"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/platform-tax-reporting/generate-reports"
raw_files:
  - "stripe-connect-platform-tax-reporting-generate-reports-2026-11-07.md"
tags: [stripe, connect, tax-reporting, private-preview]
---

## November 2026 non-US platform tax report generation

The November 7, 2026 [[stripe|Stripe]] private-preview guide describes Dashboard generation of non-US seller reports for the platform to submit. It lists January 31 and July 31 for Australia and January 31 for Canada, the EU and the UK. These are the capture’s published dates. Register with the relevant authority before generating and confirm the platform information Stripe has on file. For the regional fields, see [Canada](../../raw/stripe-connect-platform-tax-reporting-generate-reports-2026-11-07.md#L34-L73) for Canadian nexus, a separately required BN15, and the choice of a transmitter account number or representative ID matching the identifier used to access the filing portal, [Australia](../../raw/stripe-connect-platform-tax-reporting-generate-reports-2026-11-07.md#L75-L101) for the ABN or ARN and conditional TIN inputs, [UK](../../raw/stripe-connect-platform-tax-reporting-generate-reports-2026-11-07.md#L103-L129) for the 15-character HMRC platform operator ID, and [Netherlands](../../raw/stripe-connect-platform-tax-reporting-generate-reports-2026-11-07.md#L131-L161) for the EU-addressed platform TIN requirement and nexus fields.

### Generate and file

A seller must reach **Ready** before inclusion in a report. A CSV filing requirement can include a below-threshold seller or omit an otherwise eligible entry. An override cannot bypass missing or malformed information on a **Needs attention** seller. Choose new sellers and corrections as separate reports. Verify the platform details, report period and seller scope before generation. Filing incorrect platform information requires a correction. Included sellers become **Exported** after generation. The platform then submits the report to the authority. In Canada, keep Stripe-generated T619 reference IDs unique across other T619 submissions. See [readiness, confirmation and export](../../raw/stripe-connect-platform-tax-reporting-generate-reports-2026-11-07.md#L163-L198).

### Return filing feedback

Report seller-level feedback first so report-level updates affect only sellers not updated individually. Report feedback includes the identifier or XML name, date and status (**Failed submission**, **Filed** or **Rejected**). For sellers included in the generated report, CSV `seller_filing_status` accepts `failed_submission`, `filed` or `rejected`. A failed submission or rejection prevents another update until seller resubmission. `filed` can move to `rejected`. PDFs are accessible through the API after both report and seller reach **Filed**. See [feedback and status transitions](../../raw/stripe-connect-platform-tax-reporting-generate-reports-2026-11-07.md#L194-L219). The guide shows no actual authority acceptance or seller-specific filing result.

## Related Pages

- [[source-stripe-connect-platform-tax-reporting#November 2026 non-US platform tax reporting overview|Non-US platform tax reporting preview]]
- [[source-stripe-connect-platform-tax-reporting-dashboard#November 2026 non-US platform tax reporting Dashboard|Seller status in Dashboard]]
- [[source-stripe-connect-platform-tax-reporting-delivery#November 2026 non-US Connect platform tax report delivery|Non-US statement delivery]]
- [[source-stripe-connect-file-tax-forms#Readiness and overrides|Separate US 1099 filing]]
- [[stripe-tax-reporting-forms#Related routes|Tax reporting form routes]]

## Raw Sources

- [[raw/stripe-connect-platform-tax-reporting-generate-reports-2026-11-07|Generate reports for filing (non-US), 2026-11-07]]
