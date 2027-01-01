---
title: "Split Connect 1099 Tax Forms"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/split-tax-forms"
raw_files:
  - "stripe-connect-split-tax-forms-2026-12-29.md"
  - "stripe-connect-split-tax-forms-2026-11-07.md"
tags: [stripe, connect, tax-reporting, 1099]
---

## December 29, 2026 · Split tax forms

Stripe Connect splits one connected account’s 1099 totals between the old and new payees after a legal entity change during the tax year. An `Accepted with errors` filing status blocks the split even though the IRS accepted the form.

- Determine with your tax advisor whether a TIN change calls for a split, update or correction. Splits begin January 4 of the following year. Restore manually edited numerical values with **Undo edits** first. For `Accepted with errors`, review the warning, follow the correction workflow and contact Stripe support if a split is also needed.
- Enter the legal entity change date in the Dashboard. The first form ends the day before that date and the second starts on it. You can update draft split totals before filing if needed. If the original was filed, use a correction to change split totals. Identical legal entities trigger `Needs Attention`. Assign the correct name, address and TIN to each payee. Once the forms are `Ready`, click **File** to send both to the IRS. Delivery is postal only.
- A platform entity change affects the payer. For connected accounts without full Dashboard access, start with unfiled first-period forms. Allocate amounts and 1099-K transaction counts by payer period. Clear existing Delta adjustments with a CSV Delta import containing zero for each adjusted field. Omit `*_delta` columns from the first-period CSV update and verify totals. Complete filing under the original payer before changing payer details. Create and file postal-only standalone forms for the second period under the new payer using the recipient’s full name, address and TIN and no form or connected account IDs. Standard exports mask TINs. Contact support before preparing standalone forms if you lack full TINs.

November 7, 2026 described the manual-edit restriction without addressing `Accepted with errors` (lines 21–27). December 29, 2026 explicitly blocks splitting in that status and directs readers to review the warning, follow the correction workflow and contact Stripe support if a split is also needed (lines 21–27). Both captures retain the January 4 start date, payee allocation, postal-only delivery and separate payer workflow starting with unfiled first-period forms (lines 21–23 and 29–61 in both).

Evidence — [[raw/stripe-connect-split-tax-forms-2026-12-29|Split tax forms, December 29]] · Create a split, lines 21–40, especially line 25. Platform legal entity changes, lines 44–61, especially line 48.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-connect-split-tax-forms-2026-12-29|December 29, 2026 · Split tax forms]]

- [[raw/stripe-connect-split-tax-forms-2026-11-07|November 7, 2026 Connect split tax forms guide]]
