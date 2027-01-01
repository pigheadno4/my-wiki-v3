---
title: "Stripe — Import external transactions into Stripe Tax"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/imports"
raw_files:
  - "stripe-tax-imports-2026-12-29.md"
  - "stripe-tax-imports-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Import transactions into Stripe Tax

Businesses can upload external sales through Dashboard CSV imports for Stripe Tax monitoring, reporting, filing and remittance. The December 29, 2026 public preview guide specifies item ID uniqueness, date bounds and revised reporting delays.

- Use a CSV of at most 50 MB with a header and one row per line item. Keep IDs unique across ordinary and shipping items. Repeat matching shipping fields across rows for the same transaction. Both `tax_rules_at` and `posted_at` must fall on or after October 1, 2023 and no more than 31 days in the future.
- Imported records cannot be deleted. Correct them with a higher `transaction_version` or import a void to remove unintended liability. Stripe reports the supplied tax without automatic recalculation. Review gross adjustments before filing by filtering the itemized export for `determination_method` equal to `back_calculated`.

On November 7, 2026, the guide identified both item ID fields without specifying cross-item uniqueness, gave October 1, 2023 as the historical cutoff and allowed up to 2 days for processed transactions to appear in some Stripe Tax reports and interfaces (L45–50, L63, L232–236). On December 29, 2026, it explicitly required unique IDs across ordinary and shipping items, applied the same cutoff and a 31-day future limit to both `tax_rules_at` and `posted_at`, and described visibility as usually within 24 hours but sometimes taking up to 3 days (L45–50, L63, L96, L234–238).

Evidence — [[raw/stripe-tax-imports-2026-12-29|Import transactions into Stripe Tax, December 29]] · Column reference L40–96, transaction guidance L100–164, import limits and Dashboard workflow L166–196, use restrictions and reporting L200–238.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described the public preview of Dashboard CSV imports for external sales, allowing businesses to consolidate transaction data for tax obligation monitoring, reporting, filing and remittance. It covered permanent import records, versioned corrections and reconciliation of externally collected tax with Stripe’s reporting classifications.

## Key takeaways and detail locators

- **Scope and pricing.** Imports were limited to external sales. They could not correct Stripe-processed transactions or affect calculations and reporting for those transactions. Importing VAT-reportable purchases would inflate gross sales and incorrectly account for tax liability. During the public preview, CSV imports were free and did not count against entitlements or API usage limits. (L164–172, L198–207)
- **CSV preparation.** Files required a header and one row per line item, with a 50 MB maximum. Amounts used decimal values in the currency’s primary denomination. Sales allowed one shipping line item per transaction. Product tax codes requiring a performance location were unsupported. The column reference and transaction guidance specify required fields and which values must match across rows. (L32–94, L100–119, L164–171)
- **Refunds and voids.** Both required the original `source_transaction_id` in `liable_transaction_id` and negative amount fields. The single-line instructions also specified matching the original currency. A void removed the tax liability of an unintended import, but imported records could not be deleted. (L121–146, L188)
- **Corrections and re-uploads.** Stripe skipped identical records. To correct a transaction, retain `source_transaction_id`, `transaction_type` and `provider`, change the relevant fields, increase `transaction_version` and re-import. The version defaulted to `1`. Stripe retained all versions and used the highest for calculations and reporting. The Dashboard showed the original, an invalidation negating it and the corrected transaction. Import errors were downloadable as a CSV. (L42, L148–162, L174–194)
- **Tax reporting.** Stripe reported the supplied tax amount without automatically recalculating it, regardless of active registration in the location. Its tax engine independently assigned jurisdictions, rates, taxability and reasons, even when those classifications conflicted with the supplied tax. Jurisdiction-level taxable and nontaxable amounts could be approximate gross adjustments based on imported tax and Stripe’s rate. (L209–215)
- **Review before filing.** Filter the itemized export by `determination_method` equal to `back_calculated` to compare adjusted figures with unadjusted imports. Location reports could show zero taxable sales alongside nonzero imported tax and displayed a warning for gross adjustments. The guide directed users to review affected transactions before filing. (L215–222)
- **History and visibility.** Historical imports covered periods on or after October 1, 2023. Processed transactions could take up to two days to appear in some Stripe Tax reports and interfaces. Other products, including Revenue Recognition, required separate product-specific imports. (L224–236)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-imports-2026-12-29|December 29, 2026 · Import transactions into Stripe Tax]]

- [[raw/stripe-tax-imports-2026-11-07|tax/imports · 2026-11-07]]
