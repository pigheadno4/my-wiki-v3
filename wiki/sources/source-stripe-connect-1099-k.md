---
title: "November 2026 Connect 1099-K state filing"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/1099-k"
raw_files:
  - "stripe-connect-1099-k-2026-12-29.md"
  - "stripe-connect-1099-k-2026-11-07.md"
tags: [stripe, connect, 1099-k, tax-reporting, state-filing]
---

## December 29, 2026 · 1099-K form state requirements

Stripe’s December 29, 2026 Connect guide lists earlier or newly specified state filing dates and a $2,000 Vermont threshold for 2026 Form 1099-K. Use the state matrix to determine who files, which threshold and deadline apply, and whether a state ID is required.

- The federal test requires both more than $20,000 in gross reportable payments and more than 200 transactions in a calendar year. State thresholds can differ. Some agencies had yet to finalize requirements, and Stripe says updates feed into Dashboard badges and counts (lines 9–13, 111).
- Stripe files directly through State Portal or uses IRS forwarding through CFSF where sufficient. Direct state filing costs extra even where CFSF participation overlaps. State-only filing incurs a state fee even through CFSF. An IRS filing override replaces the state-only CFSF fee with the IRS e-filing fee. Contract pricing can differ (lines 17–27, 107–108).
- For withholding-only states, file directly if you withheld state taxes. Update `state_tax_withheld` so Dashboard filing exports eligible forms for you. Backup or state withholding may entail additional reporting. Supply required state IDs in Connect Tax form settings. Stripe recommends Dashboard filing by January 22, 2027, ahead of February 1 payee delivery and March 31 IRS filing deadlines (lines 40, 96–98, 109–121).

From November 7 to December 29, 2026, the due date changed from “Same as IRS” to January 31 for Arkansas, Colorado, the District of Columbia, Indiana, Kansas, Kentucky, Louisiana, Maryland, Minnesota, North Dakota, Rhode Island, South Carolina, Utah, West Virginia and Wisconsin. Previously blank dates became January 31 for Maine and February 28 for Mississippi. Vermont’s threshold rose from $600 to $2,000 (both captures, lines 47–93). The State Portal entry replaced USD 1.49 per direct filing with a pricing link, without establishing a rate change (both captures, line 107). Federal thresholds, filing responsibilities, fee rules and recommended Dashboard timing stayed the same (November 7, lines 9–36, 96–121 and December 29, lines 9–36, 96–121).

Evidence — [[raw/stripe-connect-1099-k-2026-12-29|1099-K form state requirements, December 29]] · December 29, 2026, State filing requirements, lines 38–98, especially the due date and threshold columns. See lines 17–36 for fees and 100–121 for filing routes, withholding exports, deadlines and state IDs.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect 1099-K state filing

The November 7, 2026 Connect guide describes Form 1099-K for the 2026 filing season. In this capture the federal rule uses both conditions: the calendar-year gross amount of reportable payments exceeds $20,000 and transaction count exceeds 200. State rules can differ. Stripe says some participating agencies had yet to finalize requirements and that guide updates are reflected in Dashboard status badges and counts (raw lines 9–13).

### Filing route and fees

- **State Portal:** Stripe submits to the state revenue authority. The captured direct-state rate is USD 1.49 per form, subject to contract pricing (lines 15–17, 104–110).
- **CFSF:** IRS e-filing fees include forwarding when CFSF covers the required state filing. Where direct filing is also required, the state fee applies. State-only filing has the state fee even when CFSF is used. For a federal override on a state-only CFSF form, the guide says the IRS e-filing fee applies in place of the state-only CFSF fee. Postal delivery adds a separate per-form fee (lines 15–36).
- **State withholding:** Stripe does not file the withholding-only rows. Update `state_tax_withheld`; Stripe's Dashboard filing flow exports eligible forms with that field for the platform to file directly. Backup or state withholding can have additional reporting requirements (lines 38–42, 100–113).

- [[source-stripe-connect-file-tax-forms#November 2026 Connect tax form filing]] — Dated Connect Dashboard filing windows and filing inputs.

### State matrix and deadlines

Use the form-specific state matrix for separate filing route, filer, due date, threshold, and ID columns (lines 42–98). The table lists Arkansas as CFSF at $2,500 (line 47), Illinois as State Portal at $1,000 and four transactions (line 57), and Iowa as withholding-only with a February 15 due date and $0 threshold (line 59). Connecticut's State Portal row lists April 30, the IRS threshold and a Connecticut Tax Registration Number (line 50). Wisconsin's withholding-only row points to its separate default-number footnote (lines 93, 98).

A form below the federal threshold can still show `Ready` or `Needs attention` due to grouped TINs or state thresholds. For states requiring an ID, add the state and corresponding registration or withholding ID in Dashboard **Settings → Product settings → Connect → Tax form settings**. Stripe's latest recommended Dashboard date is **January 22, 2027**. The guide separately states the IRS filing deadline of March 31 and payee delivery deadline of February 1. This snapshot supplies no present filing determination, contract price or evidence of submission or acceptance (lines 96, 100–121).

## Related Pages

- [[stripe]] and [[stripe-tax-reporting-forms#Related routes]] — provider and form-specific guidance.
- [[source-stripe-api-tax-reporting-forms-object#Form state and direct filing]] — API form fields and state.

- [[source-stripe-connect-correct-tax-forms#November 2026 Connect tax form corrections]] — Dated 1099 corrections and platform workflows.

## Raw Sources

- [[raw/stripe-connect-1099-k-2026-12-29|December 29, 2026 · 1099-K form state requirements]]

- [[raw/stripe-connect-1099-k-2026-11-07|Connect 1099-K state requirements, 2026-11-07]]
