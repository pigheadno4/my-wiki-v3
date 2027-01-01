---
title: "Stripe — Import Non-Stripe Data into Capital Underwriting"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/import-non-stripe-data"
raw_files:
  - "stripe-capital-import-non-stripe-data-2026-12-29.md"
  - "stripe-capital-import-non-stripe-data-2026-11-07.md"
tags: [stripe, capital, connect, underwriting, data-import]
---

## December 29, 2026 · Import non-Stripe data into Capital underwriting

Connect platforms can request access to import other processors’ transactions and offline payments into Stripe Capital underwriting for US connected accounts. Include Stripe transactions in the historical CSV upload so Stripe can validate the integration.

- After access is granted, share 24 months of history. Stripe checks attributes and quality but does not verify the full time span. Shorter histories may yield fewer or smaller offers.
- After preliminary analysis, automate daily uploads. Both manual and daily imports allow up to 20 files at a time. The S3 connector limit is 1 GB per file. For non-S3 storage, consult Stripe about Files API setup. Platforms sending their own Capital API offer emails must update them for fixed-term loans.

The November 7, 2026 introduction did not specify a market (lines 5–11). The December 29, 2026 guide explicitly limits imports to US connected accounts (lines 9–17). The `processor_id` example now includes `other` and `square` in place of `checks`, while both captures direct platforms to use `other` for offline payments (November 7, lines 35–38 and December 29, line 39).

Evidence — [[raw/stripe-capital-import-non-stripe-data-2026-12-29|Import non-Stripe data into Capital underwriting, December 29]] · December 29, 2026 lines 9–17, 23–31, 35–47, 49–79 and 87–95.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Access and historical import

The November 7, 2026 [[stripe|Stripe]] guide describes a gated [[stripe-capital|Capital for platforms]] underwriting workflow for connected accounts using other processors or offline payments such as cash and checks. Request access from Stripe and prepare 24 months of CSV history. After access is granted, supply the history, including Stripe transactions for integration validation. Stripe checks attributes and quality. It says it does not validate that the upload spans the full 24 months, and shorter histories can produce fewer or smaller offers (raw lines 9–23 and 68–81).

## CSV identity and amounts

Rows normally require a valid connected-account ID. Stripe can request data without those IDs, and the guide says the field is not strictly validated. Transaction IDs must be unique across all transactions for all time. Use the UTC capture date rather than authorization date, and a payer ID unique for the merchant's customer. Represent values as non-negative minor-unit integers and use the separate credit/debit fields for direction. Use the original capture currency. Use one generation timestamp for all rows in a file. The `additional_data` column is required, with blank values permitted. See raw lines 25–66 for the full layout and unknown-fee defaults.

## Daily ingestion and offer boundary

The initial Dashboard upload allows 20 CSV files at a time. The same 20-file limit applies to daily imports. Amazon S3 connector imports have a 1 GB maximum per file. For non-S3 storage the guide routes to the Files API and asks platforms to contact their Stripe representative about setup (raw lines 74–98).

Stripe says it underwrites daily based on ingested data and describes expanded eligibility within five business days after **daily sharing begins**. Individual eligibility, approval, funding and historical processing timing are outside that statement (raw lines 15–19 and 68–92).

## Loan comparison and platform email

The guide's USD comparison describes flex loans with a fixed withholding rate, 60-day minimums and a bank debit for a shortfall. Fixed-term loans have seven-day minimums and a shortfall bank debit. Their withholding is 100% until the period's minimum is met and 0% for the rest of that period. The comparison and marketing template belong to this import program. Platforms already sending their own Capital API offer emails must adapt them for the fixed-term product (raw lines 100–145).

## Related Pages

- [[stripe-capital#Offers and account context]] — Capital eligibility and account routes.
- [[source-stripe-capital-how-capital-for-platforms-works]] — country and platform program boundaries.
- [[source-stripe-api-capital-connect-financing-object]] — separate offer state.
- [[source-stripe-api-capital-financing-summary-object]] — separate financing and repayment status.
- [Amazon S3 data connector](https://docs.stripe.com/data/import-external-data/connectors/s3.md) — connector setup reference.

## Raw Sources

- [[raw/stripe-capital-import-non-stripe-data-2026-12-29|December 29, 2026 · Import non-Stripe data into Capital underwriting]]

- [[raw/stripe-capital-import-non-stripe-data-2026-11-07|Stripe — Import Non-Stripe Data into Capital Underwriting, captured November 7, 2026]]
