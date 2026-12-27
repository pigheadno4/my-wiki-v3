---
title: "Stripe — How tax amounts work"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/reports/tax-amounts"
raw_files:
  - "stripe-tax-reports-tax-amounts-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 Stripe Tax reporting guide distinguished cash-basis payment collection amounts from accrual-basis filing liability, estimated tax due and remitted tax. Stripe Tax displayed estimated tax due for users of automatic filing.

## Key takeaways and detail locators

- **Collected tax** covered completed payments processed through Stripe for which the business received full payment. **Uncollected tax** covered payments still outstanding and could be negative when credit notes, refunds or voids exceeded unpaid sales (L23–28, L52).
- **Unconfirmed tax** covered transactions whose payment collection status Stripe could not verify. Examples included third-party imports and transactions reported through the standalone Tax APIs (L29).
- **Tax liability** equaled collected, uncollected and unconfirmed tax combined. It included completed payments and finalized invoices processed through Stripe or imported into Stripe Tax, regardless of collection. In the guide’s example, one paid invoice and one finalized, sent but unpaid invoice produced 10 USD in collected tax and 20 USD in liability (L13–19, L44–53).
- **Estimated tax due** reflected liability after applicable adjustments. These varied by location and could include prior-period refunds, credits, prepayments, early filing discounts, rounding and currency conversion. **Remitted tax** was the amount paid to the tax authority when filing, calculated from estimated tax due after rounding and currency conversion (L17–18, L35–40).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-reports-tax-amounts-2026-11-07|tax/reports/tax-amounts · 2026-11-07]]
