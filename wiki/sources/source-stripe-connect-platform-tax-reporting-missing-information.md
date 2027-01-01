---
title: "Non-US platform tax missing information"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/platform-tax-reporting/missing-information"
raw_files:
  - "stripe-connect-platform-tax-reporting-missing-information-2026-12-29.md"
  - "stripe-connect-platform-tax-reporting-missing-information-2026-11-07.md"
tags: [stripe, connect, tax-reporting, private-preview]
---

## December 29, 2026 · Remediate missing tax information (non-US)

Stripe excludes sellers who meet the reporting volume threshold but lack required information from generated non-US tax reports. Under the December 29, 2026 private-preview guide, supplying the missing information moves the seller from `Needs attention` to `Ready` for subsequent reports.

- Find affected forms in **Needs attention**, review possible causes in **Payee details** and check `needs_attention_reasons` in the CSV export for detailed reasons.
- For Canada, the Netherlands and the UK, check `resident_country_codes`. Use `NOTIN` only when `tin_unknown` is true. Multiple TINs preclude that setting. Canada and the Netherlands require a residence-country TIN unless unknown. Canada requires a reason for any unknown TIN.
- For Australia, individual sellers must provide a last name of at most 40 characters. Individuals engaged in ride sourcing need an 11-digit ABN. Entity sellers must provide exactly one ABN or one foreign non-AU TIN. The birth-date range from 1900 through the current year is expressly limited to the Netherlands despite appearing in the Australia table.

On November 7, 2026, the Canada, Netherlands and UK table used `resident_country_code` (lines 29–30). On December 29, 2026, it uses `resident_country_codes` with the same residence requirement (lines 29–30). The plural label alone does not establish that multiple values are accepted. The Australian last-name reason previously said 200 while its explanation said 40 characters (November 7, lines 100–101). Both now say 40 (December 29, lines 94–95). The private-preview status, exclusion rule and remediation steps stayed the same (both captures, lines 9–21).

Evidence — [[raw/stripe-connect-platform-tax-reporting-missing-information-2026-12-29|Remediate missing tax information (non-US), December 29]] · December 29, 2026, lines 9–21 for report exclusion and diagnosis, 29–35 and 78–82 for residence and TIN checks, 94–107 for Australian last names, birth dates and tax identifiers, and 136–168 for Australian financial accounts and transactions.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 non-US platform tax missing information

The November 7, 2026 [[stripe|Stripe]] non-US private-preview guide describes **Needs attention** for sellers who meet a reporting volume threshold but lack required information. Stripe excludes them from the generated report to avoid submission failure. Supplying the missing information moves the seller to **Ready** for subsequent reports. Find forms in the **Needs attention** tab, review suspected causes in **Payee details**, then look up the detailed reason in the CSV export’s `needs_attention_reasons` row. The guide supplies no threshold amounts, correction workflow for an already-filed report, or observed filing result. See [triage and report exclusion](../../raw/stripe-connect-platform-tax-reporting-missing-information-2026-11-07.md#L9-L23).

### Regional diagnostics

- **Canada, Netherlands and UK.** The table covers residence, TIN and issuer, entity registration, address, birthplace and transaction fields. `NOTIN` is allowed only with `tin_unknown=true`, which cannot be true when multiple TINs are supplied. A residence-country TIN is required for the Netherlands and Canada unless unknown. Canada also requires a reason when a TIN is unknown and lists platform username and creation date separately. See [the Canada, Netherlands and UK table](../../raw/stripe-connect-platform-tax-reporting-missing-information-2026-11-07.md#L25-L82).
- **Australia.** The table requires an ABN from individual ride-sourcing sellers and exactly one ABN or foreign non-AU TIN for entity sellers. It covers Australian address and contact fields, at least one financial account, a maximum of five per domestic, international or online class, transaction category and account-reference requirements, and a 13-digit amount limit in cents for the listed amount fields. See [the Australia table](../../raw/stripe-connect-platform-tax-reporting-missing-information-2026-11-07.md#L84-L177).

> [!warning] Contradiction
> The Canada, Netherlands and UK currency row says “3-digit currency code” without establishing a numeric or alphabetic validation contract. See [the currency row](../../raw/stripe-connect-platform-tax-reporting-missing-information-2026-11-07.md#L74). The Australian seller last-name row labels its reason as length exceeding 200 and describes a 40-character limit. A birth-date row in the Australia section includes a limit explicitly labeled **NL only**. The guide leaves the last-name limit unresolved and does not establish that the Netherlands date bound applies to Australia. See [the affected rows](../../raw/stripe-connect-platform-tax-reporting-missing-information-2026-11-07.md#L100-L107).

## Related Pages

- [[source-stripe-connect-platform-tax-reporting-dashboard#November 2026 non-US platform tax reporting Dashboard|Non-US Dashboard status]]
- [[source-stripe-connect-platform-tax-reporting-generate-reports#November 2026 non-US platform tax report generation|Report readiness and filing feedback]]
- [[stripe-tax-reporting-forms#Form states and filing fields|Separate Tax Reporting Forms states]]

## Raw Sources

- [[raw/stripe-connect-platform-tax-reporting-missing-information-2026-12-29|December 29, 2026 · Remediate missing tax information (non-US)]]

- [[raw/stripe-connect-platform-tax-reporting-missing-information-2026-11-07|Remediate missing tax information (non-US), 2026-11-07]]
