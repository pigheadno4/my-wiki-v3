---
title: "Stripe — Automating tax calculation and reporting with the Adobe Commerce payments plugin"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/payments/tax"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-payments-tax-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## Overview

The November 7, 2026 guide described Stripe Tax as a public preview in the Adobe Commerce payments plugin. Merchants could enable tax calculation, collection and reporting for payments made through any supported Adobe Commerce payment method. The guide directed merchants using other payment solutions to contact Stripe about tax calculation and reporting APIs (L9–L13).

## Key takeaways and detail locators

- The business had to be based in a supported country. Minimum versions were PHP 7.4, Magento 2 version 2.3.7 and Adobe Commerce 2.3.7. Tax calculation and recording incurred API fees. A sandbox allowed 1,000 free API calls per day without affecting the live integration (L15–L24).
- Store administrators could enable Stripe Tax under **Stores > Settings > Configuration > Sales > Stripe Tax** and enter publishable and secret API keys from the Stripe Dashboard. **Test** used test credentials without affecting real transactions. **Live** was for production tax calculations (L30–L42).
- Administrators could configure tax-inclusive or tax-exclusive prices and discounts, with a separate tax-free, exclusive or inclusive setting for shipping. Selected exempt groups paid no tax at checkout. For selected reverse-charge groups, the buyer accounted for tax instead of the seller collecting and remitting it (L43–L49).
- Administrators could create product tax classes or assign product tax codes to existing classes. Changes required **Save Changes**. Products could use an assigned class or a configured default if their class was missing or deleted (L55–L70).
- Live calculations required tax registrations in the Stripe Dashboard. Merchants could add them through **Tax registrations** or **Tax thresholds**, with an immediate or scheduled future start. Stripe Tax calculated and collected tax only in registered locations. Stripe could alert merchants to potential registration obligations, typically when sales exceeded a jurisdiction’s threshold (L72–L76).
- Creating an Adobe Commerce admin credit memo triggered a tax reversal. **Refund Offline** left the payment untouched. **Refund** also refunded the payment online through Stripe. Partial credit memos reversed tax only for listed items. Reversals always excluded **Adjustment Fee** and **Adjustment Refund** (L78–L87).
- In countries where automatic tax reporting was unavailable, merchants could export a CSV from **Tax registrations** by choosing the country, date range and columns (L89–L96).

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-payments-tax-2026-11-07|use-stripe-apps/adobe-commerce/payments/tax · 2026-11-07]]
