---
title: "Stripe — Standalone Tax Plugin for Adobe Commerce"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/standalone-tax"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-standalone-tax-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## Overview

The November 7, 2026 guide described how merchants could install and configure the standalone Stripe Tax plugin to calculate, collect, and report taxes on supported Adobe Commerce payment methods, including non-Stripe payment solutions (L5–L9).

## Key takeaways and detail locators

- The business had to be based in a supported country. The guide linked to the country list and specified minimum versions of PHP 7.4 and Magento 2 or Adobe Commerce 2.3.7 (L13–L17).
- Download and setup were free. After activation, API fees applied to tax calculations and recording. The guide allowed 1,000 free API calls per day in a sandbox (L21).
- For initial installation, merchants ordered the module through Adobe Marketplace, ran `composer require stripe/tax` in the Adobe Commerce directory, and completed setup and cache maintenance. Production mode also required compilation and static file deployment. The separate upgrade and uninstall procedures advised backing up files and the database and preserving customizations. Upgrades were to start in a sandbox (L23–L85).
- In the store admin panel, merchants enabled Stripe Tax under Sales and entered publishable and secret API keys from their Stripe Dashboard. Test mode used test credentials without affecting real transactions. Live mode was for production tax calculations (L93–L103).
- Merchants could configure tax treatment for prices, promotions, and shipping, and optionally designate exempt or reverse charge customer groups. Under reverse charge, the buyer accounted for the tax. Merchants could map existing product tax classes to tax codes, explicitly save changes, and set defaults for products with missing or deleted classes (L104–L131).
- Before live calculations, merchants had to add tax registrations in the Stripe Dashboard through Tax registrations or Tax thresholds. Registrations could start immediately or on a future date. Stripe Tax calculated and collected tax only in registered locations. Stripe could also notify merchants of potential registration obligations (L133–L137).
- Creating an online or offline credit memo in Adobe Commerce triggered a tax reversal. **Refund Offline** left the payment untouched. The guide described **Refund** as also refunding the payment online through Stripe, without explaining how that applied to non-Stripe payments (L7–L9, L139–L144).
- Partial credit memos reversed tax only for included items. Reversals always excluded **Adjustment Fee** and **Adjustment Refund** (L146–L148).
- Where automatic tax reporting was unavailable, merchants could export transactions for a country from Tax registrations as a CSV, selecting the date range and columns (L150–L157).

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-standalone-tax-2026-11-07|use-stripe-apps/adobe-commerce/standalone-tax · 2026-11-07]]
