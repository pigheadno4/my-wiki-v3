<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/invoice-parent-contract-details -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds contract details to invoices, invoice items, and line items

## What’s new

Adds `contract_details` as a value of `parent.type` on [Invoices](https://docs.stripe.com/api/invoices/object.md?api-version=2026-12-16.preview#invoice_object-parent-type), [InvoiceItems](https://docs.stripe.com/api/invoiceitems/object.md?api-version=2026-12-16.preview#invoiceitem_object-parent-type), and [InvoiceLineItems](https://docs.stripe.com/api/invoice-line-item/object.md?api-version=2026-12-16.preview#invoice_line_item_object-parent-type). When a [Contract](https://docs.stripe.com/billing/contracts.md) generates one of these objects, `parent.type` is `contract_details`, and the object includes a `parent.contract_details` hash:

- On invoices, [parent.contract_details.contract](https://docs.stripe.com/api/invoices/object.md?api-version=2026-12-16.preview#invoice_object-parent-contract_details-contract) contains the `Contract` ID and [parent.contract_details.billing_reason](https://docs.stripe.com/api/invoices/object.md?api-version=2026-12-16.preview#invoice_object-parent-contract_details-billing_reason) is one of `activate`, `cycle`, `update`, or `cancel`.
- On invoice items, [parent.contract_details.contract](https://docs.stripe.com/api/invoiceitems/object.md?api-version=2026-12-16.preview#invoiceitem_object-parent-contract_details-contract) contains the `Contract` ID, and [parent.contract_details.terms](https://docs.stripe.com/api/invoiceitems/object.md?api-version=2026-12-16.preview#invoiceitem_object-parent-contract_details-terms) contains the contract terms that apply to the item.
- On invoice line items, [parent.contract_details.contract](https://docs.stripe.com/api/invoice-line-item/object.md?api-version=2026-12-16.preview#invoice_line_item_object-parent-contract_details-contract) contains the `Contract` ID, [parent.contract_details.invoice_item](https://docs.stripe.com/api/invoice-line-item/object.md?api-version=2026-12-16.preview#invoice_line_item_object-parent-contract_details-invoice_item) contains the ID of the `InvoiceItem` that generated the line item, and [parent.contract_details.terms](https://docs.stripe.com/api/invoice-line-item/object.md?api-version=2026-12-16.preview#invoice_line_item_object-parent-contract_details-terms) contains the contract terms that apply to the line item.

Adds a [contract](https://docs.stripe.com/api/invoices/create_preview.md?api-version=2026-12-16.preview#create_invoice-contract) parameter when you create a preview `Invoice` and a [contract](https://docs.stripe.com/api/invoices/list.md?api-version=2026-12-16.preview#list_invoices-contract) filter when you list `Invoices`.

## Impact

If your integration branches on `parent.type`, handle the `contract_details` value so you can process invoices, invoice items, and invoice line items that contracts generate. Previously, the only public value of `parent.type` on `InvoiceItems` was `subscription_details`.

Before you read `parent.subscription_details` on an `InvoiceItem`, check `parent.type`. Use `parent.contract_details.contract` to match each object to its contract.

For invoices, use `parent.contract_details.billing_reason` to tell whether the contract generated the `Invoice` when it activated, billed for a cycle, updated, or canceled. To preview a contract’s next invoice, pass `contract` when you create a preview `Invoice`. To list a contract’s invoices, filter by `contract`. To learn how contracts bill customers, see [Contracts](https://docs.stripe.com/billing/contracts.md).

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `contract_details` | Added | [Invoice.parent](/api/invoices/object?api-version=2026-12-16.preview#invoice_object-parent), [InvoiceItem.parent](/api/invoiceitems/object?api-version=2026-12-16.preview#invoiceitem_object-parent), [InvoiceLineItem.parent](/api/invoice-line-item/object?api-version=2026-12-16.preview#invoice_line_item_object-parent), [QuotePreviewInvoice.parent](/api/quotes/preview_invoices/object?api-version=2026-12-16.preview#quote_preview_invoice_object-parent) |
| `contract` | Added | [Invoice#create_preview](/api/invoices/create_preview?api-version=2026-12-16.preview#create_invoice), [Invoice#list](/api/invoices/list?api-version=2026-12-16.preview#list_invoices) |

| Value | Change | Enums |
| --- | --- | --- |
| `contract_details` | Added | [Invoice.parent.type](/api/invoices/object?api-version=2026-12-16.preview#invoice_object-parent-type), [QuotePreviewInvoice.parent.type](/api/quotes/preview_invoices/object?api-version=2026-12-16.preview#quote_preview_invoice_object-parent-type), [InvoiceLineItem.parent.type](/api/invoice-line-item/object?api-version=2026-12-16.preview#invoice_line_item_object-parent-type) |

| Field | Change | From → to |
| --- | --- | --- |
| `InvoiceItem.parent.type` | Changed | `literal('subscription_details') → enum('contract_details'\|'subscription_details')` |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `contract_details` | Added | [Invoice::Parent](/api/invoices/object?api-version=2026-12-16.preview#invoice_object-parent), [InvoiceItem::Parent](/api/invoiceitems/object?api-version=2026-12-16.preview#invoiceitem_object-parent), [InvoiceLineItem::Parent](/api/invoice-line-item/object?api-version=2026-12-16.preview#invoice_line_item_object-parent), [QuotePreviewInvoice::Parent](/api/quotes/preview_invoices/object?api-version=2026-12-16.preview#quote_preview_invoice_object-parent) |
| `contract` | Added | [InvoiceCreatePreviewParams](/api/invoices/create_preview?api-version=2026-12-16.preview#create_invoice), [InvoiceListParams](/api/invoices/list?api-version=2026-12-16.preview#list_invoices) |

| Field | Change | From → to |
| --- | --- | --- |
| `InvoiceItem::Parent.type` | Changed | `literal('subscription_details') → enum('contract_details'\|'subscription_details')` |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `contract_details` | Added | [Invoice.Parent](/api/invoices/object?api-version=2026-12-16.preview#invoice_object-parent), [InvoiceItem.Parent](/api/invoiceitems/object?api-version=2026-12-16.preview#invoiceitem_object-parent), [InvoiceLineItem.Parent](/api/invoice-line-item/object?api-version=2026-12-16.preview#invoice_line_item_object-parent), [QuotePreviewInvoice.Parent](/api/quotes/preview_invoices/object?api-version=2026-12-16.preview#quote_preview_invoice_object-parent) |
| `contract` | Added | [InvoiceCreatePreviewParams](/api/invoices/create_preview?api-version=2026-12-16.preview#create_invoice), [InvoiceListParams](/api/invoices/list?api-version=2026-12-16.preview#list_invoices) |

| Value | Change | Enums |
| --- | --- | --- |
| `contract_details` | Added | [Invoice.Parent.type](/api/invoices/object?api-version=2026-12-16.preview#invoice_object-parent-type), [QuotePreviewInvoice.Parent.type](/api/quotes/preview_invoices/object?api-version=2026-12-16.preview#quote_preview_invoice_object-parent-type), [InvoiceLineItem.Parent.type](/api/invoice-line-item/object?api-version=2026-12-16.preview#invoice_line_item_object-parent-type) |

| Field | Change | From → to |
| --- | --- | --- |
| `InvoiceItem.Parent.type` | Changed | `literal('subscription_details') → enum('contract_details'\|'subscription_details')` |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `contract_details` | Added | [Invoice.parent](/api/invoices/object?api-version=2026-12-16.preview#invoice_object-parent), [InvoiceItem.parent](/api/invoiceitems/object?api-version=2026-12-16.preview#invoiceitem_object-parent), [InvoiceLineItem.parent](/api/invoice-line-item/object?api-version=2026-12-16.preview#invoice_line_item_object-parent), [QuotePreviewInvoice.parent](/api/quotes/preview_invoices/object?api-version=2026-12-16.preview#quote_preview_invoice_object-parent) |
| `contract` | Added | [Invoice.all().$params](/api/invoices/list?api-version=2026-12-16.preview#list_invoices), [Invoice.create_preview().$params](/api/invoices/create_preview?api-version=2026-12-16.preview#create_invoice) |

| Value | Change | Enums |
| --- | --- | --- |
| `contract_details` | Added | [Invoice.parent.type](/api/invoices/object?api-version=2026-12-16.preview#invoice_object-parent-type), [QuotePreviewInvoice.parent.type](/api/quotes/preview_invoices/object?api-version=2026-12-16.preview#quote_preview_invoice_object-parent-type), [InvoiceLineItem.parent.type](/api/invoice-line-item/object?api-version=2026-12-16.preview#invoice_line_item_object-parent-type) |

| Field | Change | From → to |
| --- | --- | --- |
| `InvoiceItem.parent.type` | Changed | `literal('subscription_details') → enum('contract_details'\|'subscription_details')` |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `contractDetails` | Added | [Invoice.parent](/api/invoices/object?api-version=2026-12-16.preview#invoice_object-parent), [InvoiceItem.parent](/api/invoiceitems/object?api-version=2026-12-16.preview#invoiceitem_object-parent), [InvoiceLineItem.parent](/api/invoice-line-item/object?api-version=2026-12-16.preview#invoice_line_item_object-parent), [QuotePreviewInvoice.parent](/api/quotes/preview_invoices/object?api-version=2026-12-16.preview#quote_preview_invoice_object-parent) |
| `contract` | Added | [InvoiceCreatePreviewParams](/api/invoices/create_preview?api-version=2026-12-16.preview#create_invoice), [InvoiceListParams](/api/invoices/list?api-version=2026-12-16.preview#list_invoices) |

| Field | Change | From → to |
| --- | --- | --- |
| `InvoiceItem.parent.type` | Changed | `literal('subscription_details') → enum('contract_details'\|'subscription_details')` |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `contract_details` | Added | [Invoice.parent](/api/invoices/object?api-version=2026-12-16.preview#invoice_object-parent), [InvoiceItem.parent](/api/invoiceitems/object?api-version=2026-12-16.preview#invoiceitem_object-parent), [InvoiceLineItem.parent](/api/invoice-line-item/object?api-version=2026-12-16.preview#invoice_line_item_object-parent), [QuotePreviewInvoice.parent](/api/quotes/preview_invoices/object?api-version=2026-12-16.preview#quote_preview_invoice_object-parent) |
| `contract` | Added | [InvoiceCreatePreviewParams](/api/invoices/create_preview?api-version=2026-12-16.preview#create_invoice), [InvoiceListParams](/api/invoices/list?api-version=2026-12-16.preview#list_invoices) |

| Value | Change | Enums |
| --- | --- | --- |
| `contract_details` | Added | [Invoice.parent.type](/api/invoices/object?api-version=2026-12-16.preview#invoice_object-parent-type), [QuotePreviewInvoice.parent.type](/api/quotes/preview_invoices/object?api-version=2026-12-16.preview#quote_preview_invoice_object-parent-type), [InvoiceLineItem.parent.type](/api/invoice-line-item/object?api-version=2026-12-16.preview#invoice_line_item_object-parent-type) |

| Field | Change | From → to |
| --- | --- | --- |
| `InvoiceItem.parent.type` | Changed | `literal('subscription_details') → enum('contract_details'\|'subscription_details')` |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `ContractDetails` | Added | [InvoiceItemParent](/api/invoiceitems/object?api-version=2026-12-16.preview#invoiceitem_object-parent), [InvoiceLineItemParent](/api/invoice-line-item/object?api-version=2026-12-16.preview#invoice_line_item_object-parent), [InvoiceParent](/api/invoices/object?api-version=2026-12-16.preview#invoice_object-parent), [QuotePreviewInvoiceParent](/api/quotes/preview_invoices/object?api-version=2026-12-16.preview#quote_preview_invoice_object-parent) |
| `Contract` | Added | [InvoiceCreatePreviewParams](/api/invoices/create_preview?api-version=2026-12-16.preview#create_invoice), [InvoiceListParams](/api/invoices/list?api-version=2026-12-16.preview#list_invoices) |

| Value | Change | Enums |
| --- | --- | --- |
| `contract_details` | Added | [InvoiceParent.Type](/api/invoices/object?api-version=2026-12-16.preview#invoice_object-parent-type), [QuotePreviewInvoiceParent.Type](/api/quotes/preview_invoices/object?api-version=2026-12-16.preview#quote_preview_invoice_object-parent-type), [InvoiceLineItemParent.Type](/api/invoice-line-item/object?api-version=2026-12-16.preview#invoice_line_item_object-parent-type) |

| Field | Change | From → to |
| --- | --- | --- |
| `InvoiceItemParent.Type` | Changed | `literal('subscription_details') → enum('contract_details'\|'subscription_details')` |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `ContractDetails` | Added | [Invoice.Parent](/api/invoices/object?api-version=2026-12-16.preview#invoice_object-parent), [InvoiceItem.Parent](/api/invoiceitems/object?api-version=2026-12-16.preview#invoiceitem_object-parent), [InvoiceLineItem.Parent](/api/invoice-line-item/object?api-version=2026-12-16.preview#invoice_line_item_object-parent), [QuotePreviewInvoice.Parent](/api/quotes/preview_invoices/object?api-version=2026-12-16.preview#quote_preview_invoice_object-parent) |
| `Contract` | Added | [InvoiceCreatePreviewOptions](/api/invoices/create_preview?api-version=2026-12-16.preview#create_invoice), [InvoiceListOptions](/api/invoices/list?api-version=2026-12-16.preview#list_invoices) |

| Field | Change | From → to |
| --- | --- | --- |
| `InvoiceItem.Parent.Type` | Changed | `literal('subscription_details') → enum('contract_details'\|'subscription_details')` |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-12-16.preview`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v22.1.0-beta.2](https://github.com/stripe/stripe-ruby/releases/tag/v22.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.3.0b2](https://github.com/stripe/stripe-python/releases/tag/v17.3.0b2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v24.1.0-beta.2](https://github.com/stripe/stripe-php/releases/tag/v24.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v35.1.0-beta.2](https://github.com/stripe/stripe-java/releases/tag/v35.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.5.0-beta.2](https://github.com/stripe/stripe-node/releases/tag/v23.5.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.4.0-beta.2](https://github.com/stripe/stripe-go/releases/tag/v87.4.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.4.0-beta.2](https://github.com/stripe/stripe-dotnet/releases/tag/v53.4.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds the Contracts API for negotiated billing agreements](https://docs.stripe.com/changelog/endive/2026-12-16/contracts-api.md)
- [Adds Vipps as a payment method type for invoices](https://docs.stripe.com/changelog/endive/2026-12-16/adds-vipps-as-a-payment-method-type-for-invoices.md)
- [Adds timestamp support to Subscription billing cycle anchor updates](https://docs.stripe.com/changelog/endive/2026-12-16/billing-cycle-anchor-timestamp-update.md)
