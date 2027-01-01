---
title: "Stripe Terminal: Configure On-Reader Tips (Fleet)"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/fleet/tipping"
raw_files:
  - "stripe-changelog-clover-2026-01-28-bulgaria-currency-mapping-bgn-to-eur-2026-11-07.md"
  - "stripe-terminal-tipping-config-2025.md"
tags: [stripe, stripe-terminal, configurations, fleet, tipping]
---

## Summary

The 2026-05-01 [[stripe]] Terminal fleet guide covers on-reader tip settings through the Dashboard and the Configuration API. The 2026-11-07 base capture links to separate Dashboard and API variants.

## Key Details

**Tip modes in May**. The reader displays three suggestions before the customer presents a payment method. Smart tips switch between three percentages and three fixed amounts based on the pre-tip amount. The other modes display three percentage suggestions or three fixed amounts.

**Dashboard in May**. From a location’s details or the Manage locations page, open its configuration and edit or override **Tipping**. Choose the mode and currency, enter the suggestions, then select **Review**, **Confirm** and **Apply changes**. In this Dashboard section, Stripe says it applies the settings on the reader within 10 minutes.

**API in May**. Create or update a Configuration object with tipping settings keyed by currency. The USD example uses `tipping: { usd: { percentages: [...], fixed_amounts: [...], smart_tip_threshold: 1000 } }`. The separate on-reader guide explains that this example shows fixed amounts below USD 10 and percentages at or above USD 10. It also requires the same configuration keys for each currency in a multicurrency Configuration.

- [[raw/stripe-changelog-acacia-2024-10-28-terminal-tipping-pln-2026-11-07]] — 2024-10-28.acacia reference. PLN on-reader tipping option in Terminal Configuration Create, Update and object.

- [[raw/stripe-changelog-acacia-2025-01-27-terminal-jp-supported-country-2026-11-07]] — 2025-01-27.acacia reference. JPY on-reader tipping option in Terminal Configuration Create, Update and object.

- [[raw/stripe-changelog-basil-2025-07-30-add-terminal-tipping-currency-aed-bgn-huf-chf-ron-2026-11-07]] — 2025-07-30.basil reference. Terminal tipping additions AED, BGN, HUF and RON. The URL also includes CHF, absent from the body and tables.

- [[source-stripe-terminal-tipping-config#January 2026 Clover Bulgaria Terminal tipping currency]] — 2026-01-28.clover reference. BGN removed from Terminal tipping configuration. Stripe directs affected Bulgarian integrations to use EUR.

- [[raw/stripe-changelog-basil-2025-08-27-terminal-tipping-configuration-mxn-2026-11-07]] — 2025-08-27.basil reference. Historical MXN tipping configuration addition.

- [[raw/stripe-changelog-clover-2025-10-29-terminal-tips-gip-2026-11-07]] — 2025-10-29.clover reference. Dated Terminal tipping configuration for GIP.

### January 2026 Clover Bulgaria Terminal tipping currency

The January 28, 2026 Clover note describes a default currency mapping change for Bulgaria from BGN to EUR, with broad introductory references to Stripe systems, Dashboard and API specifications. Its Impact section limits the operational change to Terminal integrations and directs users with BGN tipping settings for Bulgarian transactions to use EUR. The REST row removes `bgn` from Terminal Configuration Create, Update and returned `tipping` settings. The July BGN addition above remains separately dated. This release gives no conversion arithmetic, automatic migration of stored presets, error response, or evidence of changes to non-Terminal balances, payments or payouts. (January changelog lines 9–21.)

Ruby, Python, PHP, Java and Node.js list Create, Update and object removals. Go and .NET show an object binding and an Update-linked parameter binding. The direct REST upgrade uses `Stripe-Version: 2026-01-28.clover`. See [[source-stripe-terminal-configurations#API Operations (May 2026)|the separate Terminal Configuration guide]], [[stripe-terminal-tipping#Fleet Configuration|Fleet Configuration]], and [[source-stripe-api-changelog#Named release families and preview companions|Clover release navigation]]. (Lines 23–74.)

## Related

- [[source-stripe-terminal-on-reader-tipping]] — detailed threshold, multicurrency and reader-specific timing. The separate guide says BBPOS WisePad 3 receives updates when it connects to the POS application, and BBPOS WisePOS E can take up to five minutes.
- [[source-stripe-terminal-configurations]] — account defaults and location overrides for Terminal configurations
- [[stripe-terminal-tipping]] — SDK-level tipping behavior and on-receipt tipping

## Raw Sources

- [[raw/stripe-changelog-clover-2026-01-28-bulgaria-currency-mapping-bgn-to-eur-2026-11-07|January 28, 2026 Clover Bulgaria Terminal tipping currency changelog]]
- [[raw/stripe-terminal-tipping-config-2025|Stripe Terminal fleet tipping guide captured 2026-05-01]]

## Related raw API references

- [[raw/stripe-terminal-fleet-tipping-2026-11-07|Stripe Terminal fleet tipping Dashboard and API index captured 2026-11-07]]
