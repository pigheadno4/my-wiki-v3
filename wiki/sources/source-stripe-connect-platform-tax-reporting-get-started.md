---
title: "Non-US platform tax reporting setup"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/platform-tax-reporting/get-started"
raw_files:
  - "stripe-connect-platform-tax-reporting-get-started-2026-12-29.md"
  - "stripe-connect-platform-tax-reporting-get-started-2026-11-07.md"
tags: [stripe, connect, tax-reporting, private-preview, csv]
---

## December 29, 2026 · Get started with Platform Tax Reporting

In Stripe’s December 29, 2026 non-US private-preview guide, platforms import quarterly seller totals through the target region’s Tax forms Dashboard tab. Validation updates each connected account’s reporting status, which appears in future exports.

- Combine platform and Stripe transactions outside Stripe when using both. Aggregate consideration less refunds, qualifying transaction counts and withheld fees and taxes by seller and quarter. Leave inactive quarters blank. Australia uses half-year filings with relative `q1` and `q2` fields and allows AUD decimals. Other countries use annual quarters and whole units.
- The guide excludes Poland from DAC-7 seller support. EU, UK and Canadian property rentals have no general threshold, with a per-listing exclusion for entity sellers exceeding 2,000 rentals in the EU or relevant rental services in the UK and Canada during the reporting period. Verify seller exclusions with a qualified tax advisor because incorrect exclusions can lead to underreporting and penalties.

November 7, 2026 listed `au_services_fees_q1`, included Poland in DAC-7 seller support and described property rental limits of EUR 2,000 or less in the EU and UK and CAD 2,000 or less in Canada (lines 60, 106, 113, 119, 128). December 29, 2026 lists `au_service_fees_q1`, expressly excludes Poland and replaces those monetary limits with the entity-seller exclusion above (lines 59, 105, 112, 118, 127). The import workflow and regional reporting periods remain unchanged (November lines 13–35, 39–67 and December lines 13–34, 38–66).

Evidence — [[raw/stripe-connect-platform-tax-reporting-get-started-2026-12-29|Get started with Platform Tax Reporting, December 29]] · Lines 9–34 cover preview access, seller selection and CSV validation. Lines 36–76 cover regional fields. Lines 78–130 cover reporting scope and exclusions.

Related — [[stripe]] · [[stripe-tax-reporting-forms]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 non-US platform tax reporting setup

The November 7, 2026 [[stripe|Stripe]] private-preview guide describes importing non-US seller activity. After onboarding the selected-region Dashboard starts accounts at **Will not file** with no reporting volume. If you use both platform and Stripe transactions, combine them outside Stripe before import. See [initial state and import choice](../../raw/stripe-connect-platform-tax-reporting-get-started-2026-11-07.md#L9-L17).

### Build and import seller totals

Retrieve Stripe transactions with the Balance Transactions API, Sigma or Dashboard reports. Use itemized **Balance change from activity** to aggregate at seller level or **Payout reconciliation** to group by payout. For each seller and quarter, aggregate gross consideration less refunds, qualifying transaction count and withheld fees and taxes. Leave quarters without activity blank. Import the mapped CSV from the target region’s tab. Validation updates status to **Ready**, **Needs attention** or **Will not file**. Later CSV exports reflect the status. See [transaction and import workflow](../../raw/stripe-connect-platform-tax-reporting-get-started-2026-11-07.md#L19-L35).

### Reporting periods and fields

Use the period when income was paid or credited. Australian reporting uses two filings per year, with `q1` and `q2` relative to each half. In H2 those fields mean July–September and October–December. The illustrated Australian service fields cover the receiving account, activity category, gross AUD income and GST, activity count, fees and GST on fees. The guide allows decimals. Non-Australian annual reporting uses `q1`–`q4` across the year and whole units without decimals. Its example has separate currency fields for consideration, fees and taxes. See [regional fields](../../raw/stripe-connect-platform-tax-reporting-get-started-2026-11-07.md#L37-L77).

### Dated reporting examples

The guide’s educational section gives Australia-connected supplies and an AUD 1 reportable-activity threshold. For goods, it lists above EUR 2,000 or above 30 transactions in its EU and UK examples, and above CAD 2,800 or above 30 transactions in Canada. Property rental has separate EUR or CAD 2,000-or-less wording. Personal services and transport rental rows show no threshold. See [the dated region and activity overview](../../raw/stripe-connect-platform-tax-reporting-get-started-2026-11-07.md#L79-L131). This material provides no determination for an individual platform or filing result.

> [!warning] Contradiction
> This guide’s DAC7 paragraph includes Poland among supported seller states. The separate November [[source-stripe-connect-platform-tax-reporting#November 2026 non-US platform tax reporting overview|private-preview overview]] lists EU product support except Poland. The captures leave applicability to a particular platform and seller unresolved. See [DAC7 seller scope](../../raw/stripe-connect-platform-tax-reporting-get-started-2026-11-07.md#L102-L113) and [overview product scope](../../raw/stripe-connect-platform-tax-reporting-2026-11-07.md#L26-L35).

## Related Pages

- [[source-stripe-connect-get-started-tax-reporting#Related Pages|Separate US tax reporting setup]]
- [[source-stripe-connect-calculation-methods#Reconcile forms in bulk|Separate US 1099 reconciliation]]

## Raw Sources

- [[raw/stripe-connect-platform-tax-reporting-get-started-2026-12-29|December 29, 2026 · Get started with Platform Tax Reporting]]

- [[raw/stripe-connect-platform-tax-reporting-get-started-2026-11-07|Get started with Platform Tax Reporting (non-US), 2026-11-07]]
