---
title: "Split Connect 1099 Tax Forms"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/split-tax-forms"
raw_files:
  - "stripe-connect-split-tax-forms-2026-11-07.md"
tags: [stripe, connect, tax-reporting, 1099]
---

## November 2026 Connect split 1099 tax forms

The November 7, 2026 [[stripe|Stripe]] guide splits one connected account’s 1099 totals between two payee entities after a change during the tax year. Examples include a business sale, an entity-type change or a TIN change. A TIN change may call for a split, update or correction depending on its cause. [Raw lines 5–17.](../../raw/stripe-connect-split-tax-forms-2026-11-07.md#L5-L17)

### Connected-account payee split

The Dashboard split opens January 4 of the following year. Select the form and enter the legal entity’s change date. A manual edit to numerical data blocks the split until **Undo edits** restores the Stripe-supplied values. The first form covers January 1 through the day before the split date. The second covers the split date through December 31. If the split forms remain drafts, the platform can update their totals before filing if needed. If the original has already been filed, change split totals through the [[source-stripe-connect-correct-tax-forms#Correction scope and resulting forms|correction workflow]]. [Raw lines 19–32.](../../raw/stripe-connect-split-tax-forms-2026-11-07.md#L19-L32)

If both forms show the same legal entity, they are marked `Needs Attention`. Assign the correct name, address and TIN to each form. The guide describes a transition to `Ready` when the payee information is distinct, followed by a separate **File** action. Split forms support postal delivery only. The capture does not show IRS acceptance or successful delivery. [Raw lines 34–40.](../../raw/stripe-connect-split-tax-forms-2026-11-07.md#L34-L40)

### Platform payer change

A platform legal entity change affects the payer and the connected-account split feature does not allocate amounts between payers automatically. For connected accounts without full Dashboard access, the guide describes separately preparing unfiled first-period forms under the original payer and standalone second-period forms under the new payer. Allocate amounts and 1099-K transaction counts per payer period. [Raw lines 42–51.](../../raw/stripe-connect-split-tax-forms-2026-11-07.md#L42-L51)

Clear existing Delta adjustments with a CSV Delta import containing zero for each adjusted field. Then use a CSV update import for first-period base totals and omit stale `*_delta` columns. Confirm totals and wait for first-period filing to complete before changing the payer details. Create standalone forms for the second period, verify both sets of forms and file the second-period forms under the new payer. Standalone forms require the recipient’s full name, address and TIN, omit form and connected-account IDs and support postal delivery only. Standard exports mask TINs. [Raw lines 50–61.](../../raw/stripe-connect-split-tax-forms-2026-11-07.md#L50-L61)

## Related Pages

- [[stripe-tax-reporting-forms#Related routes|Tax reporting form workflows]]
- [[source-stripe-connect-correct-tax-forms#Correction scope and resulting forms|Correction workflow for filed forms]]

## Raw Sources

- [[raw/stripe-connect-split-tax-forms-2026-11-07|November 7, 2026 Connect split tax forms guide]]
