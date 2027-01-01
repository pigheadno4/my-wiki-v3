---
title: "November 2026 invoice line grouping with CEL"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/group-line-items"
raw_files:
  - "stripe-invoicing-group-line-items-2026-12-29.md"
  - "stripe-invoicing-group-line-items-2026-11-07.md"
tags: [stripe, invoicing, rendering, cel]
---

## December 29, 2026 · Group invoice line items

Group one-time and subscription invoice lines in the Stripe Dashboard so customers see summaries on PDFs, hosted invoice pages and invoice emails. Groups are expanded by default. Hiding their lines displays only the group subtotal.

- Set CEL expressions in Dashboard Invoice Templates only. Each template allows 10 grouping policies, each expression allows 1,024 characters and `expand()` supports one level of publicly expandable fields. The preview uses API version `2022-11-15` and does not automatically support later versions or preview features.
- Policies process remaining ungrouped lines in order. **Filter by** returns a Boolean and **Group by** names summaries with matching strings. Unmatched lines appear under **Other** by default. Put a catch-all description policy last.

> [!warning] Contradiction
> The expression introduction says any line item field can be used, but the limitations exclude some public API fields. The purchase order example names `PO` in prose and uses `purchase_order_number` in CEL. The proration prose calls positive amounts credits and negative amounts debits, while its CEL labels positive amounts debits and all others credits (lines 33, 57, 84–85, 104 and 106).

November 7, 2026 called the feature a beta (line 32). December 29, 2026 calls it a preview and adds a separate guide link for displaying a subscription proration credit and debit as one line (lines 13 and 34). The underlying API version, expansion limit, application rules and example expressions stayed the same despite wording and table formatting edits (November lines 27–32, 68, 82–96, 102–104 and 114–159, December lines 29–34, 70, 84–86, 92–94 and 104–107).

Evidence — [[raw/stripe-invoicing-group-line-items-2026-12-29|Group invoice line items, December 29]] · December 29, 2026 lines 9–13, 23–34, 40–52, 57–76, 84–94 and 104–107.

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 invoice line grouping with CEL

The November 7, 2026 guide uses Dashboard Invoice Templates and Common Expression Language (CEL) to group line items on invoice PDFs, the hosted invoice page and invoice email. A collapsed group displays its subtotal. This guide covers presentation for one-time and subscription invoices. The separately linked Billing Scripts guide covers invoice creation and grouping in a different context (raw lines 5–21).

### Policy setup and limits

Set grouping expressions in Dashboard. Each template supports up to ten policies, each expression is limited to 1,024 characters, and Stripe's `expand()` macro can expand publicly expandable references only one level deep. The beta uses underlying API version `2022-11-15` and does not automatically support later or preview fields. The expression intro says any field on the line object can be used, while the limitations section explicitly excludes some public API fields. The capture leaves the exact accessible field inventory open (raw lines 19–32 and 53–74).

Order the policies so each takes only matching lines that are still ungrouped. **Filter by** evaluates to a Boolean. **Group by** returns a string, and identical strings share a summary named by that value. **Hide line items** collapses the group from the default expanded view. Lines left ungrouped appear under **Other** by default. Put a catch-all description policy last (raw lines 42–51, 76–96 and 153–159).

Use the invoice editor to apply a template to a new or draft invoice. A subscription editor selection applies to future invoices from the subscription. The guide allows applying a template to draft subscription invoices and excludes finalized invoices (raw lines 98–106).

### Example discrepancies

- The purchase order use-case prose refers to `PO`. Its CEL examples use `purchase_order_number` for both grouping and detection. An earlier field illustration uses `PO` (raw lines 86–95 and 112–126).
- The proration description labels positive amounts “Credits” and negative amounts “Debits.” Its expression maps amounts greater than zero to “Debits” and other amounts to “Credits.” The example leaves the intended labels unresolved (raw lines 140–152).

## Related Pages

- [[stripe]] and [[stripe-index#api/invoice-rendering-template|Invoice Rendering Template API index]]
- [[source-stripe-api-invoice-rendering-template-object#Overview|Rendering Template resource and revision]]
- [[source-stripe-billing-scripts-item-handling#Grouping and subscription status|Separate Billing Scripts grouping]]
- [CEL language definition](https://github.com/google/cel-spec/blob/master/doc/intro.md) and [invoice transitions and finalization](https://docs.stripe.com/invoicing/integration/workflow-transitions.md)

## Raw Sources

- [[raw/stripe-invoicing-group-line-items-2026-12-29|December 29, 2026 · Group invoice line items]]

- [[raw/stripe-invoicing-group-line-items-2026-11-07|November 2026 invoice grouping and CEL guide]]
