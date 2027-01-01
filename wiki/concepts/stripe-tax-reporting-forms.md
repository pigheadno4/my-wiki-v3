---
title: "Stripe Tax Reporting Forms"
type: concept
category: technology
tags: [stripe, tax, tax-reporting, connect, filing]
---

## Overview

A Stripe Tax Reporting Form represents a payee’s volume. Its type has a matching details object. See [[source-stripe-api-tax-reporting-forms-object|the Tax Reporting Form object]].

## Form states and filing fields

Draft form values can change. Form finalization is a separate field from jurisdiction filing status. Stripe includes a filing status for a jurisdiction only if the form was filed directly with that jurisdiction’s tax authority. [[source-stripe-api-tax-reporting-forms-object#Form state and direct filing|Object reference]].

- [[source-stripe-connect-1099-misc#November 2026 Connect 1099-MISC state filing|November 2026 Connect 1099-MISC state filing]] — See the dated 2026-season 1099-MISC state matrix, federal box thresholds, Dashboard filing routes, state IDs and payee delivery timing.

- [[source-stripe-connect-get-started-tax-reporting#November 2026 Connect tax reporting setup|2026 Dashboard tax reporting setup]] — Platform roles, seasonal dates, readiness overrides and payee delivery.

- [[source-stripe-connect-platform-tax-reporting-missing-information#November 2026 non-US platform tax missing information]] — Non-US tax reporting remediation for missing or invalid details in private preview.

## List, retrieve, and PDF

- [[source-stripe-api-tax-reporting-forms-list|November 2026 List Tax Reporting Forms API]] — required payee, oldest-first ordering, and form-state and type filters.
- [[source-stripe-api-tax-reporting-forms-pdf|November 2026 Tax Form PDF download]] — Files host, required ID, and the PDF prose versus JSON fixture.

- [[raw/stripe-api-tax-reporting-forms-retrieve-2026-11-07]] — Retrieve a Tax Reporting Form by its form ID.

- [[source-stripe-connect-deliver-tax-forms#Platform-built delivery with the preview API]] — November 2026 guide with private-preview List and PDF request examples and the webhook endpoint requirement.

- [[source-stripe-connect-deliver-tax-forms#November 2026 Connect tax form delivery]] — Dated Connect 1099 e-delivery, postal delivery and status evidence.

- [[source-stripe-connect-platform-tax-reporting-delivery#November 2026 non-US Connect platform tax report delivery]] — Non-US Connect tax report delivery, manual transmission and scoped download support.

## Related routes

- [[source-stripe-accounting-integrations]] — Separate Connect accounting integrations and accounting connection scope.

- [[stripe-financial-reporting]] — Separate Report Runs and their result files.

- [[source-stripe-connect-1099-k#November 2026 Connect 1099-K state filing|November 2026 Connect 1099-K state filing]] — Route 2026 Form 1099-K state filings to the dated threshold matrix, State Portal, CFSF, withholding and deadline guidance.
- [[source-stripe-connect-1099-nec#November 2026 Connect 1099-NEC state filing|November 2026 Connect 1099-NEC state filing]] — See the dated 2026-season 1099-NEC matrix and guidance for state filing responsibility, withholding exports, required IDs and the Dashboard filing date.
- [[source-stripe-connect-calculation-methods#November 2026 Connect 1099 calculation and reconciliation|November 2026 Connect 1099 calculation and reconciliation]] — See the dated Connect calculation and reconciliation guide for fee and refund treatment, UTC tax-year matching and the payout reversal and manual adjustment boundaries.

- [[source-stripe-connect-1099-misc#November 2026 Connect 1099-MISC state filing]] — Capture-dated Connect state filing matrix specific to Form 1099-MISC.

- [[source-stripe-connect-tax-id-additional-verification#November 2026 Connect Tax ID Additional Verification]] — Dated US private-preview guide for name and TIN verification and payment or payout enforcement choices.
- [[source-stripe-connect-correct-tax-forms#November 2026 Connect tax form corrections]] — Dated Connect guide for accepted-form corrections, rejection routing and form versus Account edits.
- [[source-stripe-connect-deliver-tax-forms#November 2026 Connect tax form delivery]] — Dated Connect guide for recipient channels, consent and postal delivery.
- [[source-stripe-connect-enable-w8-w9-tax-forms#November 2026 Connect W-8 and W-9 dashboard collection]] — Dated Dashboard setup, enforcement and CSV validation for W-8 and W-9 collection.
- [[source-stripe-connect-express-dashboard-taxes#November 2026 Express Dashboard tax form e-delivery|Connect tax form e-delivery]] — 2026 interface eligibility, outreach and consent timing, exact-form TIN validation and correction gates.
- [[source-stripe-connect-identify-forms-missing-information#November 2026 Connect tax forms missing information|Missing 1099 tax information]] — Dashboard diagnosis, TIN mismatch versus grouping, and Account versus form updates.

- [[source-stripe-connect-file-tax-forms#November 2026 Connect tax form filing]] — Dated Connect Dashboard filing windows and filing inputs.

- [[raw/stripe-connect-modify-tax-forms-2026-11-07]] — Exact November tax-form change variant selector.

- [[source-stripe-connect-express-dashboard-taxes#November 2026 Express Dashboard tax support FAQs]] — Express Dashboard support on consent, form availability, tax details and platform contact.

- [[source-stripe-connect-express-dashboard-taxes#November 2026 Express Dashboard tax form walkthrough]] — Express Dashboard tax walkthrough for e-delivery, verification and form retrieval.

- [[source-stripe-connect-platform-tax-reporting#November 2026 non-US platform tax reporting overview]] — Non-US Platform Tax Reporting scope, availability and supported workflow.

- [[source-stripe-connect-platform-tax-reporting-collection#November 2026 non-US platform tax data collection]] — Non-US platform tax data collection, validation and verification in private preview.

- [[source-stripe-connect-platform-tax-reporting-generate-reports#November 2026 non-US platform tax report generation]] — Non-US platform tax report generation and filing feedback in private preview.

- [[source-stripe-connect-platform-tax-reporting-modify#November 2026 non-US platform tax report modifications]] — Non-US platform tax report edits and correction scope in private preview.

- [[source-stripe-connect-identify-forms-missing-information#November 2026 Connect 1099 verification and payout eligibility]] — US Connect verification data and capability-related payout threshold scope.

- [[source-stripe-connect-split-tax-forms#November 2026 Connect split 1099 tax forms]] — Connect split 1099 forms in the stated correction and ownership workflow.

- [[raw/stripe-connect-supported-embedded-components-documents-2026-11-07]] — Embedded Documents 1099 display and consent navigation capture.

- [[source-stripe-connect-enable-w8-w9-tax-forms#November 2026 Connect W-8 and W-9 collection eligibility and forms]] — Connect W-8 and W-9 eligibility, forms and collection options.

- [[source-stripe-connect-w8-w9-tax-forms-manage#November 2026 managing Connect W-8 and W-9 requests]] — W-8 and W-9 request states, withdrawal, export and job constraints.

## Sources

- [[raw/stripe-api-tax-reporting-forms-2026-11-07]] — Tax Reporting Forms family and operation map.

## December 2026 documentation

- [[source-stripe-connect-platform-embedded-taxes-walkthrough#December 29, 2026 · Embedded components 1099 walkthrough for platforms|Embedded components 1099 walkthrough for platforms]] — December 2026 Stripe Connect walkthrough for platform support teams covering embedded 1099 consent, optional paper-copy requests in account management and downloads in documents.
- [[source-stripe-connect-platform-express-dashboard-taxes#December 29, 2026 · 1099 tax season for Connect platforms|1099 tax season for Connect platforms]] — December 2026 Stripe Connect guide to 1099 season preparation, platform support and finding a 1099 in Express or a Stripe-issued 1099-K in the Dashboard.
- [[source-stripe-connect-platform-express-dashboard-taxes-communication#December 29, 2026 · 1099 email timeline and templates for platforms|1099 email timeline and templates for platforms]] — December 2026 Stripe Connect guide to pre-filing confirmation and post-filing 1099 retrieval emails for platforms using Express Dashboard or embedded e-delivery.
- [[source-stripe-connect-express-dashboard-taxes#December 29, 2026 · Express 1099 troubleshooting and FAQ templates for platforms|Express 1099 troubleshooting and FAQ templates for platforms]] — December 2026 Stripe Express 1099 troubleshooting guide and sample help-center answers for platforms covering invitations, account access, postal-copy requests and form-specific thresholds.
- [[source-stripe-connect-platform-express-dashboard-taxes-implementation#December 29, 2026 · Prepare your platform for 1099 e-delivery|Prepare your platform for 1099 e-delivery]] — December 2026 Stripe Connect guide to preparing for 1099 e-delivery before Stripe outreach and reminding connected accounts already emailed.
- [[source-stripe-connect-express-dashboard-taxes#December 29, 2026 · Express Dashboard 1099 walkthrough for platforms|Express Dashboard 1099 walkthrough for platforms]] — December 2026 Stripe Connect walkthrough for platform support teams covering tax year 2026 Express 1099 confirmation, consent and download for connected accounts without embedded components.
- [[source-stripe-connect-get-started-tax-reporting#December 29, 2026 · Configure tax form settings|Configure tax form settings]] — December 2026 Stripe Connect Dashboard guide to configuring 1099 defaults and supplying a valid US payer TIN before filing through Stripe, including for platforms with non-US tax IDs.
- [[source-stripe-connect-file-tax-forms#December 29, 2026 · File tax forms with states|File tax forms with states]] — December 2026 Stripe Connect guide to state 1099 filing, withholding exclusions, override checks and CF/SF state warnings from tax year 2026.
- [[source-stripe-connect-file-tax-forms#December 29, 2026 · US tax reporting for Connect platforms|US tax reporting for Connect platforms]] — December 2026 Stripe Connect guide to US 1099 filing responsibility, Accounts v1 and v2 issuance exclusions, form thresholds and consolidation across connected accounts.
- [[source-stripe-connect-get-started-tax-reporting#December 29, 2026 · Test 1099 integrations|Test 1099 integrations]] — December 2026 Stripe Connect guide to year-round sandbox 1099 filing, immediate processing of original forms from tax year 2025 onward and filing status webhook tests.
- [[source-stripe-connect-enable-w8-w9-tax-forms#December 29, 2026 · W-8 and W-9 tax forms|W-8 and W-9 tax forms]] — Stripe Connect Dashboard private-preview guide for US platforms screening connected accounts for W-8 and W-9 collection.
- [[source-stripe-connect-enable-w8-w9-tax-forms#December 29, 2026 · How connected accounts submit W-8 and W-9 forms|How connected accounts submit W-8 and W-9 forms]] — December 2026 Stripe Connect guide to connected-account W-8 and W-9 submission, embedded onboarding skip restrictions and verification.

- [[source-stripe-api-accounts-update#December 29, 2026 · W-8 and W-9 additional verifications|W-8 and W-9 additional verifications]] — Stripe Connect Accounts v1 private-preview guide for US platforms requesting W-8 or W-9 certification from connected accounts and configuring enforcement.

- [[source-stripe-connect-test-tax-form-corrections#December 29, 2026 · Test the Tax Form Corrections API in a sandbox|Test the Tax Form Corrections API in a sandbox]] — December 2026 Stripe Connect preview guide for platforms responsible for connected accounts’ tax reporting, covering numerical and payee corrections on federally accepted sandbox 1099 forms, acceptance with errors, pending state filing limits and separate Dashboard submission.

- [[source-stripe-connect-enable-w8-w9-tax-forms#December 29, 2026 · Enable W-8 and W-9 collection|Enable W-8 and W-9 collection]] — Stripe Connect Dashboard guide to enabling W-8 and W-9 collection for eligible connected accounts and requesting forms separately from existing accounts.
- [[source-stripe-connect-express-dashboard-taxes#December 29, 2026 · Deliver tax forms with an interface built by Stripe|Deliver tax forms with an interface built by Stripe]] — Stripe Connect 1099 delivery guide for choosing a Stripe-built interface, collecting consent before filing and helping payees with TIN download issues.
- [[source-stripe-connect-file-tax-forms#December 29, 2026 · File your 1099 tax forms|File your 1099 tax forms]] — December 2026 Stripe Connect guide to queueing 1099 forms and resolving IRS warnings on filings accepted with errors for tax year 2026 onward.
- [[source-stripe-connect-get-started-tax-reporting#December 29, 2026 · Get started with tax reporting|Get started with tax reporting]] — December 2026 Stripe Connect 1099 Dashboard guide to the US payer TIN required for filing and IRS acceptance with errors requiring follow-up from tax year 2026.

- [[source-stripe-connect-platform-tax-reporting-get-started#December 29, 2026 · Get started with Platform Tax Reporting|Get started with Platform Tax Reporting]] — December 2026 Stripe Connect non-US private-preview guide to importing quarterly seller totals by region and checking DAC-7 seller coverage and property rental exclusions.

- [[source-stripe-connect-platform-tax-reporting-collection#December 29, 2026 · Collection, validation and verification of tax reporting information (non-US)|Collection, validation and verification of tax reporting information (non-US)]] — Stripe Connect non-US private-preview guide to tax data collection, country-specific ID checks and enforcement for connected accounts.
- [[source-stripe-connect-platform-tax-reporting-missing-information#December 29, 2026 · Remediate missing tax information (non-US)|Remediate missing tax information (non-US)]] — December 2026 non-US private-preview guide to resolving `Needs attention` forms and checking regional seller information.
- [[source-stripe-connect-identify-forms-missing-information#December 29, 2026 · Remediate missing tax information|Remediate missing tax information]] — Stripe Connect 1099 remediation guide covering filing status, correction eligibility, state replacements and private-preview W-9 requests for missing or mismatched TINs.
- [[source-stripe-connect-1099-k#December 29, 2026 · 1099-K form state requirements|1099-K form state requirements]] — Stripe Connect’s December 2026 guide to 2026 Form 1099-K state thresholds, deadlines, filing responsibilities and fees.
- [[source-stripe-connect-1099-misc#December 29, 2026 · 1099-MISC form state requirements|1099-MISC form state requirements]] — December 2026 Stripe Connect guide to 1099-MISC state filing deadlines, thresholds, filing responsibility and required IDs for the 2026 tax season.
- [[source-stripe-connect-w8-w9-tax-forms-manage#December 29, 2026 · Manage W-8 and W-9 form requests|Manage W-8 and W-9 form requests]] — Stripe Connect Dashboard guide to W-8 and W-9 request status, filtered withdrawal, export eligibility and job tracking.
- [[source-stripe-connect-1099-nec#December 29, 2026 · 1099-NEC form state requirements|1099-NEC form state requirements]] — December 2026 Stripe Connect 1099-NEC guide to US state thresholds, filing responsibility, withholding exports, IDs and deadlines.
- [[source-stripe-connect-correct-tax-forms#December 29, 2026 · Correct tax forms|Correct tax forms]] — December 2026 Stripe Connect guide to filed 1099 corrections, forms accepted with errors and rejection routing.
- [[source-stripe-connect-split-tax-forms#December 29, 2026 · Split tax forms|Split tax forms]] — December 2026 Stripe Connect guide to splitting 1099 forms between payees, handling `Accepted with errors` and reporting a platform payer change.
