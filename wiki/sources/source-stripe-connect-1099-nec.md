---
title: "November 2026 Connect 1099-NEC state filing"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/1099-nec"
raw_files:
  - "stripe-connect-1099-nec-2026-12-29.md"
  - "stripe-connect-1099-nec-2026-11-07.md"
tags: [stripe, connect, 1099-nec, tax-reporting, state-filing]
---

## December 29, 2026 · 1099-NEC form state requirements

Use Stripe’s December 29, 2026 Connect matrix to determine the 1099-NEC threshold, filing route, deadline and required ID for each US state. Eleven state thresholds changed from the November capture, and Maine now has a listed filing deadline.

- The federal threshold is $2,000 or more in total reportable payments. Some 2026 state rules remain provisional. Backup or state withholding can create additional reporting obligations (lines 9–15).
- Dashboard filing submits forms to the IRS and qualifying states. State Portal filings incur an additional per-form fee. CFSF generally forwards IRS-filed forms without an additional fee, though Stripe files directly where required. You must file directly with a withholding-only state only if you withheld state taxes. Enter the amount in `state_tax_withheld`. When you file in the Dashboard, Stripe automatically exports eligible forms with `state_tax_withheld` for you to file with those states (lines 77–84).
- Provide required IDs in Connect tax form settings. Delaware and Pennsylvania typically reject filings missing an issued ID. Stripe recommends Dashboard filing by January 22, 2027 for the February 1 IRS filing and payee delivery deadline (lines 90–96).

From November 7 to December 29, 2026, Arkansas rose from $600 to $2,500 and Mississippi fell from $601 to $600.01. California, Delaware, Hawaii, Idaho, Maine, Massachusetts, Montana, Oregon and Pennsylvania moved from $600 to the IRS threshold of $2,000. Maine’s previously unspecified due date became the IRS due date (both captures, lines 11, 22–23, 26, 30–31, 38, 40, 43, 45, 56–57). The State Portal fee disclosure changed from a quoted USD 1.49 per form to a pricing link with no amount stated. This does not establish a price change (both captures, line 82). Filing responsibilities, ID requirements and federal timing remained unchanged (November 7, lines 17–96 and December 29, lines 17–96).

Evidence — [[raw/stripe-connect-1099-nec-2026-12-29|1099-NEC form state requirements, December 29]] · December 29, 2026, lines 17–73 for the state matrix and footnotes, 77–86 for filing routes and form statuses, and 88–96 for deadlines and IDs.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect 1099-NEC state filing

Stripe's November 7, 2026 Connect guide gives a federal 1099-NEC threshold of $2,000 or more in total reportable payments for the 2026 tax season. State requirements differ. Stripe warns that some participating agencies had yet to finalize their rules and that backup or state withholding can add reporting requirements (raw lines 9–17).

### Filing routes, fees and IDs

The Dashboard Tax forms view submits to the IRS and qualifying states. The guide lists USD 1.49 per 1099-NEC form submitted directly to a State Portal. CFSF forwards IRS-filed forms to participating states without an additional forwarding fee, with exceptions where Stripe submits directly. Withholding-only routes use `state_tax_withheld`: the Dashboard exports eligible forms with the reported amount for the platform to file directly with the state. Grouped TINs and state thresholds can cause below-federal-threshold forms to appear `Ready` or `Needs attention` (lines 75–88).

Provide a required state registration or withholding ID in **Settings → Product settings → Connect → Tax form settings**. The guide says Delaware and Pennsylvania typically reject a filing if an issued ID is missing. Wisconsin has a separate default-number footnote (lines 68–73, 94–96).

- [[source-stripe-connect-file-tax-forms#November 2026 Connect tax form filing]] — Dated Connect Dashboard filing windows and filing inputs.

### State matrix and filing dates

Use the form-specific matrix for filing route, filer, due date, threshold, and state ID. The Arkansas row shows CFSF at $600 (line 22). Colorado is withholding-only with March 31 and a $0 threshold (line 24). Delaware shows State Portal at $600 and an EIN (line 26). Idaho shows CFSF at $600, February 28, and an Idaho Withholding Account Number (line 31). The 1099-NEC raw row locators are:

- Alabama 19, Alaska 20, Arizona 21, Arkansas 22, California 23, Colorado 24, Connecticut 25, Delaware 26, District of Columbia 27, Florida 28, Georgia 29
- Hawaii 30, Idaho 31, Illinois 32, Indiana 33, Iowa 34, Kansas 35, Kentucky 36, Louisiana 37, Maine 38, Maryland 39, Massachusetts 40
- Michigan 41, Minnesota 42, Mississippi 43, Missouri 44, Montana 45, Nebraska 46, Nevada 47, New Hampshire 48, New Jersey 49, New Mexico 50, New York 51
- North Carolina 52, North Dakota 53, Ohio 54, Oklahoma 55, Oregon 56, Pennsylvania 57, Rhode Island 58, South Carolina 59, South Dakota 60, Tennessee 61, Texas 62
- Utah 63, Vermont 64, Virginia 65, Washington 66, West Virginia 67, Wisconsin 68, Wyoming 69

The guide gives **January 22, 2027** as Stripe's latest recommended Dashboard filing date for the IRS and states. Separately it gives **February 1** as the deadline for IRS filing and delivery to payees. This capture supplies no particular platform's filing determination or acceptance result (lines 71–73, 90–96).

## Related Pages

- [[stripe]] and [[stripe-tax-reporting-forms#Related routes]] — provider and form-specific tax reporting routes.
- [[source-stripe-api-tax-reporting-forms-object#Form state and direct filing]] — API direct-filing fields and form state.
- [File forms with states](https://docs.stripe.com/connect/tax-forms-state-requirements) and [Add a state registration or withholding ID](https://docs.stripe.com/connect/tax-forms-state-requirements#add-state-reg) — the separate guides linked by this capture.

## Raw Sources

- [[raw/stripe-connect-1099-nec-2026-12-29|December 29, 2026 · 1099-NEC form state requirements]]

- [[raw/stripe-connect-1099-nec-2026-11-07|Connect 1099-NEC state requirements, 2026-11-07]]
