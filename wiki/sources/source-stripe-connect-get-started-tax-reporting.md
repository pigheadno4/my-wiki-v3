---
title: "November 2026 Connect tax reporting setup"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/get-started-tax-reporting"
raw_files:
  - "stripe-connect-test-tax-reporting-2026-12-29.md"
  - "stripe-connect-tax-form-settings-2026-12-29.md"
  - "stripe-connect-get-started-tax-reporting-2026-12-29.md"
  - "stripe-connect-tax-year-changeover-2026-11-07.md"
  - "stripe-connect-test-tax-reporting-2026-11-07.md"
  - "stripe-connect-tax-form-settings-2026-11-07.md"
  - "stripe-connect-get-started-tax-reporting-2026-11-07.md"
tags: [stripe, connect, tax-reporting]
---

## December 29, 2026 · Test 1099 integrations

Connect platforms can file 1099 forms in a sandbox year-round and test webhook handling against filing status changes. Stripe immediately files only original forms for tax year 2025 and later. Corrections and replacements do not receive immediate filing.

- Use the Dashboard’s Tax reporting view and follow the live filing steps. Contact the Stripe account team if sandbox access is missing. Federal submissions go to the IRS test environment and do not count as IRS filings. Direct state filings are simulated as `Accepted` without transmission to state authorities. Combined Federal/State Filing status follows federal status.
- Federal status usually changes from `Filed` to `Accepted`, `Accepted with errors` or `Rejected` within minutes. If the IRS test environment does not respond within about 3.5 minutes, Stripe marks every form in that filing `Rejected` without a reason. A timeout does not indicate faulty form data.
- To simulate a TIN mismatch, set the payee name exactly to `irs_iris_tin_mismatch` before filing. Stripe adds the error only after the IRS test environment receives the filing. The form shows `Accepted` for 2025 and `Accepted with errors` for 2026 onward. Otherwise normal status and timeout rules apply.
- Create the `tax.form.updated` endpoint with the Tax Forms API beta `Stripe-Version` header. Verify signatures before processing events and use Stripe’s public IP addresses if allowlisting. Validate live filing after the IRS portal opens in January. Sandbox acceptance does not guarantee live acceptance.

November 7, 2026 limited sandbox filing to the IRS filing season and suggested simulated webhook events beforehand (lines 11, 25–37, 60). December 29, 2026 documents year-round sandbox filing, immediate processing only for original forms from tax year 2025 onward, and filing-driven webhook tests with the Tax Forms API beta `Stripe-Version` header (lines 9–22, 24–33, 51–57, 80). It adds timeout and TIN mismatch scenarios (lines 35–45). Both guides retain January live validation and the same live email consent conditions (November lines 39–45, 49, 60, December lines 47–49, 59–65, 69, 80). December omits November’s explicit restriction on sandbox e-delivery emails (November line 31). The edit establishes neither sandbox email support nor a rollout date.

Evidence — [[raw/stripe-connect-test-tax-reporting-2026-12-29|Test 1099 integrations, December 29]] · Lines 9–22, File tax forms in a sandbox lines 24–33, Filing timeouts lines 35–37, Simulate an IRS TIN mismatch lines 39–45, Validate your live filing lines 47–49, Use the tax.form.updated webhook lines 51–57, E-delivery and the documents embedded component lines 59–65 and Timing expectations lines 67–80

## December 29, 2026 · Configure tax form settings

Platforms filing 1099 forms through Stripe must provide a valid US payer TIN even if their platform account uses a non-US tax ID. The Dashboard defaults to the platform’s legal business name and tax ID and allows a different payer legal entity.

- Platforms can change almost all settings for unfiled 1099 forms. Changing the default form type can automatically update those forms. If an Administrator configured defaults during 1099 onboarding, the platform can grant a team member full access to the Tax reporting view by assigning the Tax Analyst role.
- Add state registration or withholding IDs where required. For 1099-K, an electronic payment facilitator must supply the payment settlement entity’s name and phone number.
- With Optional Postal Delivery, Stripe mails forms to connected accounts that lack e-delivery consent at filing or are ineligible for e-delivery. The settings guide separately describes paper-copy requests through the account’s respective interface when Stripe-built e-delivery is also enabled. The December settings edit does not clarify which interfaces support requests.

November 7, 2026 described the platform’s legal business name and tax ID as the payer defaults and allowed a different legal entity (line 23). December 29, 2026 retains both choices and explicitly requires a valid US payer TIN to file through Stripe. Platforms using a non-US tax ID must supply that US TIN before filing. The added note cites the IRS requirement for an issuer EIN or SSN when filing through IRIS (lines 23 and 28–30). The edit does not establish when enforcement began. Delivery and form-specific settings remain unchanged (November lines 28–66, December lines 32–70).

Evidence — [[raw/stripe-connect-tax-form-settings-2026-12-29|Configure tax form settings, December 29]] · Lines 13–15, Common settings lines 17–30, Delivery method settings lines 32–45, 1099-K settings lines 47–55, 1099-MISC settings lines 57–63 and 1099-NEC settings lines 65–70

## December 29, 2026 · Get started with tax reporting

Platforms use Stripe’s Connect Tax reporting Dashboard to create, modify, file and deliver 1099 forms for connected accounts. Filing through Stripe requires a valid US payer TIN, and IRS acceptance with errors requires follow-up for tax year 2026 and later.

- The account owner or a team Administrator configures 2026 defaults even for returning platforms. Include Delaware or Pennsylvania IDs during setup if filing there to avoid possible rejection. For e-delivery, enable both e-delivery and outreach. Eligible connected accounts using Stripe-built e-delivery can request paper copies when optional postal delivery is enabled. The guide does not specify which interfaces support requests. Confirm a US return address for postal delivery. Stripe automatically falls back to postal delivery when e-delivery is enabled and the connected account has not consented at filing.
- The checklist marks January 12 as tentative for e-filing, although the filing instructions give that date without qualification. January 22 is the recommended latest filing date for the February 1 postmark deadline. `File` covers `Ready` and `Ready!` forms. Explicitly update the filing requirement before filing a `Needs attention` form as-is. `Filed` means transmitted and awaiting acceptance. Download and manually submit `Exported` forms to the appropriate state.

The November 7, 2026 guide moved directly from Dashboard access to the checklist and listed ordinary acceptance and rejection (lines 11–15, 112–114, 140–146). December 29, 2026 adds the valid US payer TIN prerequisite for filing through Stripe and `Accepted with errors` in all three filing filters, with IRS follow-up instructions for tax year 2026 onward (lines 13–15, 113–115, 141–148). December also documents paper-copy requests for eligible connected accounts using Stripe-built e-delivery when optional postal delivery is enabled, without specifying which interfaces support requests. It adds US postal return address confirmation and a postal fee reference. Both captures describe automatic postal fallback when e-delivery is enabled and the connected account has not consented at filing (November lines 90–94, December lines 88–92).

Evidence — [[raw/stripe-connect-get-started-tax-reporting-2026-12-29|Get started with tax reporting, December 29]] · Lines 11–15, 21–41, 43–67, 69–94, 96–115, 135–161 and 163–175

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect tax reporting setup

This [[stripe|Stripe]] guide documents the platform Dashboard setup for tax year 2026. Tax Analysts and Administrators can access all tax features. The account owner or a team Administrator can configure tax-form defaults.

### Setup, outreach and filing window

- Configure tax settings for 2026 even if the platform used the product before. Choose the default form type, calculation method, filer type and transaction types, confirm payer information, add applicable state IDs and set delivery preferences. Review forms missing a payee name, address or TIN.
- The capture schedules outreach beginning in the week of November 3 and says Stripe waits seven days after enablement. January 4 is the recommended last day to enable outreach. January 15 is the last possible automated send date. Setup tells platforms planning e-delivery to enable both e-delivery and outreach; the calendar prose describes outreach if opted into e-delivery or outreach. See the separate e-delivery guide for interface and invitation conditions.
- The checklist calls January 12 tentative as the first e-filing day. Later filing prose gives January 12 without that qualifier. January 22 is the recommended latest filing day for the listed February 1 postmark deadline. February 12 is the listed last day for automatic identity updates onto the tax year's unfiled drafts.
- **File** selects `Ready` and `Ready!` forms. Filing a `Needs attention` form as-is requires an explicit filing-requirement update. If e-delivery is enabled but the payee has not consented when the platform files, the guide describes postal fallback to the address on the form.

- [[raw/stripe-connect-platform-express-dashboard-taxes-implementation-2026-11-07]] — Implementation checklist for Express Dashboard 1099 e-delivery and advance outreach.

### November 2026 Connect tax year changeover

New-year collection can start while prior-year forms still need filing or correction. The guide says forms are generated once the new year starts and a payment is made. It describes carrying forward prior-year settings, with a **Tax year settings** dialog when there are none. It separately says users create new settings during the changeover. Keep that wording alongside the year-specific setup instructions above. [Year boundary and settings](../../raw/stripe-connect-tax-year-changeover-2026-11-07.md#L13-L21)

Choose a year in **Tax reporting** or **Tax form settings**. A year with no activity opens **Tax form defaults**. Configure and save defaults to activate it. Without saved defaults, **Tax reporting** shows onboarding. The guide describes an automatic Dashboard switch when new-year forms are available and separately says an explicitly selected year persists across logins. It gives no precedence between these behaviors. [Year selection and changeover](../../raw/stripe-connect-tax-year-changeover-2026-11-07.md#L23-L50)

The guide says a year becomes available when it launches while the platform has a Stripe account with defaults configured. It excludes years launched before the account and says generated 1099s remain visible for the year even when unfiled. [Historical year visibility](../../raw/stripe-connect-tax-year-changeover-2026-11-07.md#L52-L62)

### November 2026 Connect tax reporting tests

Sandbox testing covers embedded component rendering, API authentication and calls, error handling, and webhook receipt. Contact the Stripe account team if sandbox Tax reporting is unavailable. Filing and filing-triggered end-to-end testing are unavailable before the IRS e-filing portal opens in January. A complete end-to-end test requires the active filing season. Use an account with prior-year filed and e-delivered forms, if available, to test Documents display. Filing triggers e-delivery, and Stripe sends no sandbox e-delivery email notifications even during filing season. [Sandbox coverage and filing limits](../../raw/stripe-connect-test-tax-reporting-2026-11-07.md#L9-L31)

Before filing season, send a sample `tax.form.updated` with the Dashboard webhook simulator. The guide describes the event for filing and changes to IRS or state filing status, with the form ID, status and filing metadata. Verify incoming signatures. Simulator checks establish handler behavior for a sample event. [Webhook simulation](../../raw/stripe-connect-test-tax-reporting-2026-11-07.md#L33-L37)

In the live scenario described, filing sends a Stripe email to connected accounts with e-delivery consent when Stripe outreach is enabled or the platform submitted consent through the API. If Documents is empty, check for filed and e-delivered forms, recorded consent and configured form types. See [[source-stripe-connect-deliver-tax-forms#Stripe-built e-delivery|Stripe-built e-delivery]] for interface requirements. The guide suggests live end-to-end validation after the portal opens and gives general timing, separate from the dated filing calendar above. [Live consent and Documents checks](../../raw/stripe-connect-test-tax-reporting-2026-11-07.md#L39-L45) · [Testing timeline](../../raw/stripe-connect-test-tax-reporting-2026-11-07.md#L47-L60)

### Dashboard status and follow-up

- Overall, federal and state filing status are separate Dashboard views. `Filing` means queued, `Filed` means transmitted and awaiting acceptance, and `Accepted` or `Rejected` records the authority's outcome. `Exported` means the platform must download the export and submit it manually to the appropriate state. The capture states a 60-day window from initial submission to file corrected forms with the IRS in its rejection guidance.
- TIN status is separate. In the Tax Form Editor, `Mismatch` or `Missing` calls for corrected payee details. If filing as-is, the guide says to set **Required even if incomplete**. `Overwritten` and `Provided` can still be filed, with the guide directing platforms to verify those name/TIN combinations.
- Delivery status tracks a separate payee workflow. For example, `Delivering` indicates sent and awaiting receipt, while `Delivered` reflects successful delivery. Pre-filing confirmation and paperless consent also have separate filters. These are dated Dashboard workflow descriptions.

- [[source-stripe-connect-platform-tax-reporting-dashboard#November 2026 non-US platform tax reporting Dashboard]] — Non-US Platform Tax Reporting Dashboard, statuses and follow-up.

## November 2026 Connect 1099 tax form settings

A platform can change almost all 1099 settings for unfiled forms. Changing the default form type can update those forms automatically. If an Administrator configured the defaults during 1099 onboarding, the platform can assign a Tax Analyst full access to the Tax reporting view. Payer legal name and TIN, address and phone default to the platform account’s information. Change the payer tax identity when needed and supply applicable state registration or withholding IDs. [Dashboard permissions and common settings](../../raw/stripe-connect-tax-form-settings-2026-11-07.md#L13-L26)

Stripe-built e-delivery covers Embedded Components, Express Dashboard and full Stripe Dashboard. When enabled, Stripe describes notifying accounts with a viable email, subject to rare exceptions. A consenting user can access a form immediately once available. An account without previous Express access must claim Express before accessing forms there. Postal delivery uses the platform's US return address. The settings let the platform disable postal delivery, use it for all accounts, or choose **Optional Postal Delivery**. Under the optional setting, Stripe automatically mails forms at filing to accounts without e-delivery consent or ineligible for e-delivery. [Delivery modes and filing fallback](../../raw/stripe-connect-tax-form-settings-2026-11-07.md#L28-L41)

- [[source-stripe-global-payouts-tax-reporting#November 2026 US tax reporting for Global Payouts]] — Separate dated US Global Payouts 1099 settings. Stripe delivery is postal there, and sender-managed electronic delivery requires recipient consent.

The settings guide also describes a separate ability to request a paper copy through the account's respective Stripe-built interface when optional postal delivery and Stripe-built e-delivery are enabled. The [[source-stripe-connect-express-dashboard-taxes#Interface and consent|companion delivery guide]] says the paper-copy request is available only in Express Dashboard when the platform enables paper delivery. The captures leave the request option’s scope across interfaces unresolved. See [[source-stripe-connect-deliver-tax-forms#Stripe-built e-delivery|Stripe-built e-delivery]] for the separate delivery workflow. [Settings description](../../raw/stripe-connect-tax-form-settings-2026-11-07.md#L36-L41) · [Express paper-copy request](../../raw/stripe-connect-express-dashboard-taxes-2026-11-07.md#L144-L146)

For 1099-K, choose payments including or excluding fees, filer type and transaction type. When the filer type is electronic payment facilitator (EPF), provide the payment settlement entity's name and phone. 1099-MISC and 1099-NEC also offer payouts only. The 1099-MISC payment box can be overridden by CSV on individual forms. See [[source-stripe-connect-calculation-methods#How Stripe calculates amounts|calculation methods]] for the separate amount definitions. This settings guide provides no observed filing or delivery outcome. [Form-specific settings](../../raw/stripe-connect-tax-form-settings-2026-11-07.md#L43-L66)

## Related Pages

- [[stripe-tax-reporting-forms#Form states and filing fields]]
- [[source-stripe-api-tax-reporting-forms-object#Form state and direct filing]]
- [[source-stripe-connect-file-tax-forms#November 2026 Connect tax form filing]]
- [[source-stripe-connect-express-dashboard-taxes#November 2026 Express Dashboard tax form e-delivery]]
- [[source-stripe-connect-calculation-methods#November 2026 Connect 1099 calculation and reconciliation]]

- [[source-stripe-connect-platform-tax-reporting-get-started#November 2026 non-US platform tax reporting setup]] — Non-US Platform Tax Reporting setup and region-scoped requirements in private preview.

## Raw Sources

- [[raw/stripe-connect-test-tax-reporting-2026-12-29|December 29, 2026 · Test 1099 integrations]]

- [[raw/stripe-connect-tax-form-settings-2026-12-29|December 29, 2026 · Configure tax form settings]]

- [[raw/stripe-connect-get-started-tax-reporting-2026-12-29|December 29, 2026 · Get started with tax reporting]]

- [[raw/stripe-connect-get-started-tax-reporting-2026-11-07|Get started with tax reporting]]
- [[raw/stripe-connect-tax-form-settings-2026-11-07|Connect 1099 tax form settings]]
- [[raw/stripe-connect-tax-year-changeover-2026-11-07|Connect tax year changeover, captured 2026-11-07]]
- [[raw/stripe-connect-test-tax-reporting-2026-11-07|Connect tax reporting tests, captured 2026-11-07]]
