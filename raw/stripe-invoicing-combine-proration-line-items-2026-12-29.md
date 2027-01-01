<!-- Source URL: https://docs.stripe.com/invoicing/combine-proration-line-items -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Combine proration line items

Render credit and debit proration line items for each subscription update as a grouped line.

> Combining proration line items is in [private preview](https://docs.stripe.com/release-phases.md). Functionality might change during development.

When you change a subscription item partway through a billing period, Stripe creates two [proration](https://docs.stripe.com/billing/subscriptions/prorations.md) line items. One is a credit for the unused time at the old price or quantity. The other is a debit for the remaining time at the new one. Customers can find these pairs hard to read, especially after several changes in the same period.

When you combine proration line items, the invoice shows each credit and debit pair as one line item that describes the change and shows the sum of the two amounts. Combining only affects how Stripe presents the invoice. The amounts billed and the underlying API resources stay the same.

You can combine proration line items only for subscriptions that use [flexible billing mode](https://docs.stripe.com/billing/subscriptions/billing-mode.md).

### Get early access to combined prorations.

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/invoicing/combine-proration-line-items" \
  -d '{"email": "EMAIL", "preview": "subscriptions_net_prorations_preview"}'
```

## How combining works 

Stripe combines the credit and debit that result from one change to one subscription item. The invoice presents the two line items as one line item, with a description of what changed and an amount equal to the credit plus the debit.

For example, a customer subscribes to the Pro plan with 3 seats at 10 USD per seat each month, starting on November 1. On November 16, halfway through the billing period, they increase to 5 seats.

**Before**: The invoice shows the credit and the debit as two line items.

| Line item description | Amount |
| --- | --- |
| Unused time on 3 × Pro after 16 Nov 2026 | -15 USD |
| Remaining time on 5 × Pro after 16 Nov 2026 | 25 USD |

**After**: The invoice presents the same two line items as one line item.

| Line item description | Amount |
| --- | --- |
| Changed from 3 to 5 × Pro as of 16 Nov 2026 | 10 USD |

In both cases, the customer owes 10 USD for the change.

### API resources 

Combining proration line items is a presentation-only grouping. It doesn’t change the underlying API resources:

- The [invoice](https://docs.stripe.com/api/invoices/object.md) still contains separate [invoice line items](https://docs.stripe.com/api/invoice-line-item/object.md) for the credit and for the debit, each with its own amount, taxes, and discounts.
- The [invoice items](https://docs.stripe.com/api/invoiceitems/object.md) that Stripe creates for the prorations stay the same.

### Where combined line items appear 

The combined line item appears everywhere Stripe presents the invoice.

| Where | Who sees it | What it shows |
| --- | --- | --- |
| Dashboard | You | The combined line item, which you can expand to see the separate credit and debit line items |
| [Hosted invoice page](https://docs.stripe.com/invoicing/hosted-invoice-page.md) | Your customer | The combined line item, which your customer can expand to see the separate credit and debit line items |
| Invoice PDF | Your customer | The combined line item only |
| Invoice emails | Your customer | The combined line item only |

## Turn on combined proration line items 

Combine proration line items through a Dashboard setting that applies to your whole account. You don’t need to make any API integration changes.

1. Go to **Settings** > **Billing** > [Invoices](https://dashboard.stripe.com/settings/billing/invoice) in the Dashboard.
2. In the **Subscription prorations** section, turn on **Combine proration line items**.
3. Select **Save**.

The setting is off by default. Stripe combines proration line items only for subscription changes that you make after you turn on the setting. Turning on the setting doesn’t change existing invoices.

If you turn off the setting, existing invoices don’t change. Stripe still displays previously combined proration credits and debits together on those invoices.

## Test combined proration line items 

To test combined proration line items, turn on the setting in a [sandbox](https://docs.stripe.com/sandboxes.md). Create a subscription that uses [flexible billing mode](https://docs.stripe.com/billing/subscriptions/billing-mode.md), then change the quantity or price of one of its items partway through the billing period. View the resulting invoice to see the combined line item.

## Limitations

- You can combine proration line items only for subscriptions that use [flexible billing mode](https://docs.stripe.com/billing/subscriptions/billing-mode.md).
- Pending proration invoice items that Stripe created before you turned on the setting aren’t combined. They appear as separate line items when Stripe adds them to an invoice.
- Stripe combines the credit and debit from one change to one subscription item. If a customer changes the same item several times in a billing period, or changes several items, the invoice shows one combined line item for each change to each item.
