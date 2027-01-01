---
title: "Modify Tax Reports (Non-US)"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/platform-tax-reporting/modify"
raw_files:
  - "stripe-connect-platform-tax-reporting-modify-2026-11-07.md"
tags: [stripe, connect, tax-reporting, private-preview, csv]
---

## November 2026 non-US platform tax report modifications

The November 7, 2026 [[stripe|Stripe]] capture describes seller edits for non-US [[stripe-tax-reporting-forms|platform tax reporting]] in private preview. The Dashboard generates a seller record for each connected account for a given tax year. A platform can export, correct, and reimport the seller’s CSV or create a standalone seller by supplying an `external_account_id`. The `stripe_account_id` itself cannot be changed. [Raw lines 5–17](../../raw/stripe-connect-platform-tax-reporting-modify-2026-11-07.md#L5-L17) and [raw lines 80–87.](../../raw/stripe-connect-platform-tax-reporting-modify-2026-11-07.md#L80-L87)

### Export and import

Dashboard exports respect applied filters, allow masking sensitive values, and expose `needs_attention_reasons` for seller records in Needs attention. Only admins can download unredacted sensitive information by default. The account team handles enabling that access for a tax analyst. Exports expire seven days after initiation. [Raw lines 19–30.](../../raw/stripe-connect-platform-tax-reporting-modify-2026-11-07.md#L19-L30)

The import cap is 75 MB. For generated reports, imported values take precedence over subsequent updates to the connected account. Contact the account team to return to Stripe-supplied values. Imports do not carry values across tax years. A blank input cell preserves an existing value. Use `SET_EMPTY` to clear it. For a seller included in the report, an omitted transaction amount defaults to 0 and an omitted currency to the seller country's default currency. [Raw lines 32–60.](../../raw/stripe-connect-platform-tax-reporting-modify-2026-11-07.md#L32-L60)

### Filing and seller country

The initial `filing_requirement` is `DEFAULT`, which uses thresholds. For complete records, `NOT_REQUIRED` prevents filing even above the threshold and `FILE_EVEN_IF_BELOW_THRESHOLD` permits filing below it. The guide disallows an override for sellers with incomplete information. Override the seller country only when both original and new countries are in the EU. For reporting in multiple countries, the guide describes importing an additional seller entry with the second country and adjusting the existing entry. The guide provides no observed filing or authority acceptance result. [Raw lines 62–74.](../../raw/stripe-connect-platform-tax-reporting-modify-2026-11-07.md#L62-L74)

### Regional CSV fields

Writing `financial_accounts` replaces the seller's existing list of financial account JSON objects. Australia separates `BANK_ACCOUNT` and `ONLINE_ACCOUNT` and lists different details for each. The non-AU transaction schema combines the activity prefix with quarter suffixes `q1`–`q4`. Its illustrated consideration, fees, and tax amounts use full units without decimals. The AU schema uses `q1` and `q2` within the stated H1 or H2 reporting period. For example, within H2 2024, `q1` is Q3 2024. The illustrated AUD gross income, GST, and fee amounts permit up to two decimal places. [Raw lines 127–201.](../../raw/stripe-connect-platform-tax-reporting-modify-2026-11-07.md#L127-L201)

> [!warning] Contradiction
> The `other_entity_ins_and_issued_by_country_codes_and_types` row says “Not relevant in AU” and includes AU in Relevant Regions. The adjacent EIN rows omit AU. Australian applicability of the additional-EIN field remains unresolved in this capture. [Raw lines 99–103.](../../raw/stripe-connect-platform-tax-reporting-modify-2026-11-07.md#L99-L103)

## Related Pages

- [[source-stripe-connect-platform-tax-reporting-dashboard#November 2026 non-US platform tax reporting Dashboard|Non-US tax reporting Dashboard and ID status]]
- [[source-stripe-connect-platform-tax-reporting-missing-information#November 2026 non-US platform tax missing information|Non-US missing seller information]]
- [[stripe-tax-reporting-forms#Related routes|Platform tax reporting routes]]

## Raw Sources

- [[raw/stripe-connect-platform-tax-reporting-modify-2026-11-07|November 7, 2026 non-US private-preview report modification capture]]
