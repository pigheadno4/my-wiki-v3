---
title: "Stripe — Calculating tax on custom fees in Adobe Commerce"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/adobe-commerce/cookbooks/tax-additional-fees"
raw_files:
  - "stripe-use-stripe-apps-adobe-commerce-cookbooks-tax-additional-fees-2026-12-29.md"
  - "stripe-use-stripe-apps-adobe-commerce-cookbooks-tax-additional-fees-2026-11-07.md"
tags: [stripe, adobe-commerce]
---

## December 29, 2026 · Integrate a custom fee to the tax calculation

The Adobe Commerce cookbook shows how a custom fee developer can use Magento observers to include taxable fees in Stripe Tax calculations. Both credit memo examples now use `amount_tax` for the fee tax to refund.

- Choose the event for the calculation stage and item or whole document. For quotes and invoices, pass the total `amount`, `tax_class_id` and `code` to `addAdditionalFee()` on `additional_fees_container`. Account for both parent and child quantities when they can vary independently. (L26–L71)
- After invoice tax calculation, `getAdditionalFeesTax()` returns tax and base tax keyed by fee code. For credit memos, retain `amount` and the invoice fee `code`, and replace `tax_class_id` with `amount_tax`. (L73, L267–L279)

On November 7, 2026, the item example used `tax_amount` with `$taxAmount`, the whole credit memo example used `tax_amount` with `$taxClassId`, and its PHP class was `AddAdditionalFeeForInvoice` (L324, L338–L339, L349, L359, L374). On December 29, 2026, both examples used `amount_tax` with `$taxAmount`, and `AddAdditionalFeeForCreditmemo` matched the XML registration and filename (L324, L338–L339, L349, L359, L374). The refund instructions were unchanged in both captures (L267–L279).

Evidence — [[raw/stripe-use-stripe-apps-adobe-commerce-cookbooks-tax-additional-fees-2026-12-29|Integrate a custom fee to the tax calculation, December 29]] · L42–L73 for event selection and invoice results, L267–L279 for refund requirements, L322–L328 and L338–L378 for the corrected credit memo examples.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Adobe Commerce cookbook described how a custom fee developer could use Magento observers to include taxable fees in Stripe Tax calculation requests for orders, invoices and credit memos. It covered both individual items and whole documents, including how to specify fee tax refunds. The recipe did not identify a module version. (L5–L24, L42–L53, L267–L279)

## Key takeaways and detail locators

- For quotes and invoices, the developer supplied the total fee as `amount`, its tax class as `tax_class_id` and its identifier as `code`. The observer called `addAdditionalFee()` on the event’s `additional_fees_container` with this array. A fee of 3 per unit for two units meant sending 6. (L26–L42, L53–L67)
- For order items during quote calculation, the event was `stripe_tax_additional_fee_item`. For the entire quote, it was `stripe_tax_additional_fee_quote`. (L46–L47, L75–L88, L123–L136)
- Invoice items used `stripe_tax_additional_fee_invoice_item` and whole invoices used `stripe_tax_additional_fee_invoice`. Credit memo items used `stripe_tax_additional_fee_creditmemo_item` and whole credit memos used `stripe_tax_additional_fee_creditmemo`. (L48–L51)
- For bundles where fees could apply to either parent or child items, the module sent events for both. The developer needed to account for both quantities when they could be set independently. (L69–L71)
- After invoice tax calculation, `getAdditionalFeesTax()` on the item or invoice returned tax and base tax values keyed by fee code. Developers could use these values to populate custom database fields. (L73)
- The credit memo instructions retained `amount`, removed `tax_class_id` and required the fee tax to refund in `amount_tax`. The fee `code` had to match the invoice so Stripe could identify which component to reduce. (L267–L279)

> [!warning] Contradiction
> The refund instructions used `amount_tax` with `$taxAmount`, but the item example used `tax_amount` with `$taxAmount` and the whole credit memo example used `tax_amount` with `$taxClassId`. The whole credit memo XML and filename specified `AddAdditionalFeeForCreditmemo`, while the PHP declared `AddAdditionalFeeForInvoice`. The recipe did not resolve these differences. (L269–L276, L322–L326, L338–L340, L349, L359, L372–L376)

## Related

- [[stripe]]
- [[stripe-adobe-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-adobe-commerce-cookbooks-tax-additional-fees-2026-12-29|December 29, 2026 · Integrate a custom fee to the tax calculation]]

- [[raw/stripe-use-stripe-apps-adobe-commerce-cookbooks-tax-additional-fees-2026-11-07|use-stripe-apps/adobe-commerce/cookbooks/tax-additional-fees · 2026-11-07]]
