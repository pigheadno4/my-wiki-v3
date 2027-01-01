---
title: "Stripe — US sales tax filing with TaxJar"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/file-with-stripe"
raw_files:
  - "stripe-tax-file-with-stripe-2026-12-29.md"
  - "stripe-tax-file-with-stripe-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · File with Stripe in the US

The December 29, 2026 guide describes enrolling in automated US sales tax filing through TaxJar from the Stripe Dashboard. Merchants review upcoming returns by location and period before processing begins.

- Enrollment requires Stripe Tax setup, added tax registrations, Tax Complete, a US-based bank account and state-specific filing information. Keep sufficient funds for remittance and check whether a debit blocker requires ACH originator IDs. The first available period depends on application timing, filing frequency and state deadlines. (L19–22, L43–50)
- Stripe includes transactions with automatic tax enabled and excludes unmigrated subscriptions. The guide directs merchants to import additional platform sales by CSV without explaining how that condition applies to imports. Request changes before 6 pm ET on the 6th. Accurate filings require no further action and processing can begin as early as the 7th. (L68–80, L96–101, L121–125)

November 7, 2026 linked unmigrated subscriptions to `billing/taxes/migration.md` (L101). December 29, 2026 points to `tax/subscriptions/update.md` (L101). Both captures retain the automatic tax inclusion rule and subscription exclusion (L96–101), the conditional ACH guidance and the instruction to send state filing-frequency notices to TaxJar Support (L43, L50). The latter two passages were reworded without changing the actions.

Evidence — [[raw/stripe-tax-file-with-stripe-2026-12-29|File with Stripe in the US, December 29]] · L15–22, L28–39, L43–62, L68–80, L84–101, L121–125

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described automated sales tax filing through TaxJar in all 46 US locations with a state-level sales and use tax. It covered enrollment in the Stripe Dashboard, merchant review responsibilities, tax remittance and deadlines for requesting changes.

## Key takeaways and detail locators

- Enrollment required Stripe Tax setup and added tax registrations, a Tax Complete subscription, a US-based bank account and state-specific filing information. Merchants selected a location under **Locations > Collecting and filing**. Stripe created a TaxJar account for new users and directed existing account holders to TaxJar Support. (L19–39)
- TaxJar used the merchant’s bank account to remit collected tax. Merchants needed to maintain sufficient funds and might need to add ACH originator IDs if a debit blocker was enabled. (L43)
- The first available filing period depended on the application date, filing frequency and state processing deadlines. Merchants could request overdue returns separately and needed to send state notices of frequency changes to TaxJar Support. (L47–50)
- TaxJar reviewed applications after submission. **Under review** required no immediate action, with outreach within two weeks if more information was needed. **Automatic filing** indicated enrollment and filing before the location’s next deadline. The Dashboard also identified incomplete, cancelled and attention-required applications. (L54–64)
- Stripe sent a monthly summary before processing. Merchants were responsible for checking totals and included transactions for accuracy and completeness by location and period. (L68–72)
- The guide directed merchants to import additional sales from other platforms by CSV. It also limited filing to transactions with automatic tax enabled, excluding manual invoices without Stripe Tax, manual tax rates, sales before activation and unmigrated subscriptions. It did not explain how the automatic tax condition applied to imported transactions. (L76–80, L96–101)
- Stripe based returns on tax actually collected. Prior prepayments reduced the amount owed and currently due prepayments increased it. Stripe automatically applied applicable timely filing discounts. Jurisdictional rounding, refunds and incomplete addresses could also affect filed and remitted amounts. (L84–90)
- Stripe deducted refunds and returns from gross sales in the refund period regardless of the original sale date. When refunds exceeded sales and created a negative balance, Stripe carried them forward to the next period and applied them once sufficient sales were available. (L92)
- The guide specified UTC for itemized exports. Exported transactions could differ from the filing because some taxes, such as local amusement taxes, might be filed separately. (L105–117)
- Accurate filings required no further action after review. Processing could begin as early as the 7th of the month. Merchants had to submit **Request changes** before 6 pm ET on the 6th. The guide specified an email update within three business days and a separate completion email. Completed filings were available in TaxJar Filing History. (L121–125)
- The guide separately identified Canada Simplified GST/HST and EU Non-Union OSS through Ireland and linked to the non-US filing guide. Filing for other countries and registrations was in private preview, with an email waitlist for requesting access. (L11, L127–139)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-file-with-stripe-2026-12-29|December 29, 2026 · File with Stripe in the US]]

- [[raw/stripe-tax-file-with-stripe-2026-11-07|tax/file-with-stripe · 2026-11-07]]
