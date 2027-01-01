---
title: "November 2026 US tax reporting for Global Payouts"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/global-payouts/tax-reporting"
raw_files:
  - "stripe-global-payouts-tax-reporting-2026-11-07.md"
tags: [stripe, global-payouts, tax-reporting, 1099]
---

## November 2026 US tax reporting for Global Payouts

The November 7, 2026 guide describes live-only private-preview reporting. Stripe drafts 1099 forms for Global Payouts to US recipients. It determines US scope using the recipient's address country, or their recipient country if an address is unavailable. Review, file and deliver through the Dashboard Tax forms page, selecting Global Payouts if you also use Connect (raw lines 5–33).

### Set up reporting and calculate totals

Set up each tax year with payer details, state registration or withholding IDs, and delivery preference. Choose 1099-NEC or 1099-MISC. The latter also requires the income type. The `Payouts only` method includes payouts posted during the tax year, including payouts sent before reporting setup. Stripe uses the amount the recipient received, excludes Stripe fees and converts to USD at the posted-date rate. Drafts update daily and changes can take up to two days to appear. Edits and CSV import can change totals or form details (raw lines 31–52).

### Complete and deliver forms

- Add missing TINs and addresses before filing. Global Payouts leaves TIN collection to the sender, and Stripe does not verify the entered TIN with the IRS. Missing information can put a form in `Needs attention` (raw lines 54–60).
- Stripe's delivery options for Global Payouts are postal. **Required** mails every filed form, **Optional** mails forms to recipients without paperless consent, and **Disabled** leaves delivery to the business. For self-delivery, download the PDF. The guide instructs businesses to collect recipient consent before sending an electronic form and to record it as `Paperless delivery consent` in the editor or `paperless_delivery_consent` in CSV (raw lines 62–74).

### Using Global Payouts and Connect together

The dated comparison lists 1099-K, split forms, Stripe electronic delivery and transaction-log export among the unavailable Global Payouts features. Stripe creates separate Global Payouts and Connect forms even for the same recipient. The product selected in the Dashboard controls which forms can be filed or exported. Form type and calculation settings are per product, while business information, state filing IDs and delivery preferences are shared (raw lines 76–93).

## Related Pages

- [[stripe]] and [[stripe-index#Additional Stripe documentation|Additional Stripe documentation]]
- [[stripe-index#Connect tax reporting|Connect tax reporting index]]
- [[source-stripe-connect-get-started-tax-reporting#November 2026 Connect 1099 tax form settings|Separate Connect 1099 settings]]
- [[source-stripe-connect-cross-border-payouts-to-recipients-compare-global-payouts#Related Pages|Connect and Global Payouts comparison routes]]

## Raw Sources

- [[raw/stripe-global-payouts-tax-reporting-2026-11-07|November 2026 US Global Payouts tax reporting guide]]
