---
title: "Stripe — Test the Tax Form Corrections API in a sandbox"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-tax-reporting-forms]
canonical_url: "https://docs.stripe.com/connect/test-tax-form-corrections"
raw_files:
  - "stripe-connect-test-tax-form-corrections-2026-12-29.md"
---

## December 29, 2026 · Test the Tax Form Corrections API in a sandbox

Stripe’s December 29, 2026 guide explains how Connect platforms with at least one sandbox connected account for which they are responsible for tax reporting can test the preview Tax Form Corrections API on eligible filed 1099-K, 1099-MISC and 1099-NEC forms. The API creates retrievable, unfiled correction forms that the platform must review, attest to and submit in the Dashboard to file.

- Ask Stripe to enable Tax Forms API read access and Tax Form Corrections API access for the sandbox. Obtain Dashboard Tax reporting access and use a sandbox key with `Stripe-Version: 2026-10-28.preview; retrieve_tax_forms_beta=v1` on every request. Contact your Stripe account team if Dashboard access is missing.
- Select a finalized, filed sandbox form with federal status `Accepted` or `Accepted with errors`, no pending state filing and no existing correction in `corrected_by`. State rejection alone does not block correction after federal acceptance. A sandbox key cannot correct a live form.
- Retrieve the original before sending replacement values. Omitted fields retain their values and explicit zeros replace them. Use only the numerical group matching the form type. Send non-negative USD decimal strings with at most two decimal places and non-negative integer counts. To replace 1099-K monthly volumes, supply all 12 amount objects with `volume_decimal` in January–December order at indexes `0` through `11`. The card-not-present amount cannot exceed their sum.
- Use separate eligible originals for numerical and payee tests. Never combine numerical and payee changes in one request. A numerical change creates one `totals_changed` form. A name, address or TIN change creates a `totals_changed` form with the original payee and zero totals plus a `payee_changed` form with the corrected payee and original totals. Changing only `treasury_tipped_occupation_code` creates one `payee_changed` form. Identify forms by `correction_type`, retrieve every returned form and check the Dashboard. The original’s `corrected_by` identifies only the first form in a two-form chain.

Evidence — [[raw/stripe-connect-test-tax-form-corrections-2026-12-29|Test the Tax Form Corrections API in a sandbox, December 29]] · December 29, 2026 capture, lines 5–21 for scope and filing, 23–35 for platform tax reporting responsibility, access and preview version, 38–54 for eligibility and sandbox timeouts, 56–76 for original retrieval and replacement semantics, 78–117 for numerical corrections and amount limits, 119–140 for payee outcomes, 142–160 for verification and Dashboard filing, and 162–177 for error handling.

## Related

[[stripe]] · [[stripe-tax-reporting-forms]]

## Raw Sources

- [[raw/stripe-connect-test-tax-form-corrections-2026-12-29|December 29, 2026 · Test the Tax Form Corrections API in a sandbox]]

