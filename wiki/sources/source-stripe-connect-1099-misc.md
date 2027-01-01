---
title: "November 2026 Connect 1099-MISC state filing"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/1099-misc"
raw_files:
  - "stripe-connect-1099-misc-2026-12-29.md"
  - "stripe-connect-1099-misc-2026-11-07.md"
tags: [stripe, connect, 1099-misc, tax-reporting, state-filing]
---

## December 29, 2026 · 1099-MISC form state requirements

The December 29, 2026 Stripe Connect guide revises US state filing deadlines and thresholds for 1099-MISC forms. Use each state’s row to determine whether Stripe files, when filing is due and which ID to provide.

- The general federal threshold is $2,000 or more in total reportable payments. Stripe supplies $10 for royalties, $10 for payments in lieu of dividends or interest and $0.01 for fishing boat proceeds. Some 2026 state requirements remain provisional. Backup or state withholding may create additional obligations (lines 9–23).
- Stripe files directly through State Portal for an additional fee per form. CFSF generally forwards IRS filings without an additional state fee after IRS filing. Stripe handles exceptions requiring direct filing. For withholding-only states, enter `state_tax_withheld` and file eligible Dashboard exports yourself if you withheld state tax (lines 85–94).
- Provide required IDs in Connect tax form settings. Delaware and Pennsylvania typically reject filings missing an issued ID. Stripe recommends filing in the Dashboard by January 22, 2027 to allow for February 1 payee delivery. The IRS filing deadline is March 31 (lines 79–81, 98–104).

From November 7 to December 29, 2026, 24 jurisdictions changed their listed due date from “Same as IRS” to January 31. California, Delaware, Hawaii, Idaho, Maine, Massachusetts, Michigan, Montana, New Mexico, Oregon and Pennsylvania changed from $600 to “Same as IRS” for the threshold. Mississippi changed from $601 to $600.01. Filing routes and ID columns stayed the same (both captures, lines 25–77). The November 7 guide quoted 1.49 USD per direct state filing. The December 29 guide links to pricing without stating an amount (both captures, line 90).

Evidence — [[raw/stripe-connect-1099-misc-2026-12-29|1099-MISC form state requirements, December 29]] · State matrix and footnotes, lines 25–81. Filing routes and below-threshold statuses, lines 85–94. Filing and delivery dates and state IDs, lines 96–104.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect 1099-MISC state filing

The November 7, 2026 Connect capture describes the 2026 tax season. It gives a federal 1099-MISC general threshold of $2,000 or more in total reportable payments, with separate defaults of $10 for royalties, $10 for payments in lieu of dividends or interest, and $0.01 for fishing boat proceeds. State requirements can differ and some had yet to be finalized. Backup or state withholding can create additional reporting requirements (raw lines 9–23).

### Filing routes and IDs

- **State Portal:** Stripe directly submits the forms and the guide lists an additional USD 1.49 per form for direct state filing.
- **CFSF:** Federal filing can forward the form to participating states, with no additional state fee for that forwarding after IRS filing. The guide notes exceptions that still require direct filing, which Stripe handles.
- **State withholding:** A withholding-only row applies when state tax was withheld. Enter the amount in `state_tax_withheld`; the Dashboard exports eligible forms with that field for the platform to file with the state. Forms below the federal threshold can still show `Ready` or `Needs attention` due to grouped TINs or state thresholds (lines 83–96).

When the state requires an appropriate ID, provide it in **Settings → Product settings → Connect → Tax form settings**. The guide says Delaware and Pennsylvania typically reject 1099-MISC filings missing an issued state ID. It separately provides a Wisconsin withholding-number default when omitted (lines 76–81, 102–104).

### State matrix and dates

The matrix locates filing route, whether Stripe files, due date, threshold, and the requested state number (lines 25–81). For example, Delaware is State Portal at $600 with an EIN (line 34), Idaho is CFSF at $600 with February 28 and a withholding account number (line 39), and Iowa is withholding-only with February 15 and a $0 threshold (line 42). The November 2026 raw row locators are:

- Alabama 27, Alaska 28, Arizona 29, Arkansas 30, California 31, Colorado 32, Connecticut 33, Delaware 34, District of Columbia 35, Florida 36, Georgia 37
- Hawaii 38, Idaho 39, Illinois 40, Indiana 41, Iowa 42, Kansas 43, Kentucky 44, Louisiana 45, Maine 46, Maryland 47, Massachusetts 48
- Michigan 49, Minnesota 50, Mississippi 51, Missouri 52, Montana 53, Nebraska 54, Nevada 55, New Hampshire 56, New Jersey 57, New Mexico 58, New York 59
- North Carolina 60, North Dakota 61, Ohio 62, Oklahoma 63, Oregon 64, Pennsylvania 65, Rhode Island 66, South Carolina 67, South Dakota 68, Tennessee 69, Texas 70
- Utah 71, Vermont 72, Virginia 73, Washington 74, West Virginia 75, Wisconsin 76, Wyoming 77

The latest recommended Dashboard filing date is **January 22, 2027**. The guide separately gives **February 1** for delivery to payees and **March 31** for IRS filing. Exact obligations and filing outcomes for a platform are outside this snapshot (lines 79–81, 98–104).

## Related Pages

- [[stripe]] and [[stripe-tax-reporting-forms#Form states and filing fields]] — provider and Tax Reporting Forms routes.
- [[source-stripe-api-tax-reporting-forms-object#Form state and direct filing]] — API form state and direct-filing fields.
- [File forms with states](https://docs.stripe.com/connect/tax-forms-state-requirements) and [Add a state registration or withholding ID](https://docs.stripe.com/connect/tax-forms-state-requirements#add-state-reg) — the separate guides linked by this capture.

## Raw Sources

- [[raw/stripe-connect-1099-misc-2026-12-29|December 29, 2026 · 1099-MISC form state requirements]]

- [[raw/stripe-connect-1099-misc-2026-11-07|Connect 1099-MISC state requirements, 2026-11-07]]
