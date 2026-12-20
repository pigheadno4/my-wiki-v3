<!-- Source URL: https://docs.stripe.com/changelog/dahlia/2026-03-25/invoice-items-decimal-quantity -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds decimal quantity support for Invoice Items and Invoice Line Items

## What’s new

Adds support for decimal quantities with up to 12 decimal places of precision when creating or updating [Invoice Items](https://docs.stripe.com/api/invoiceitems.md?api-version=2026-03-25.dahlia) and [Invoice Line Items](https://docs.stripe.com/api/invoice-line-item.md?api-version=2026-03-25.dahlia). The new [quantity_decimal](https://docs.stripe.com/api/invoiceitems/object.md?api-version=2026-03-25.dahlia#invoiceitem_object-quantity_decimal) parameter accepts string values in decimal format.

The existing [quantity](https://docs.stripe.com/api/invoiceitems/object.md?api-version=2026-03-25.dahlia#invoiceitem_object-quantity) property is now deprecated but still available. Stripe will remove `quantity` in a future breaking API version, so use only `quantity_decimal` for new integrations.

## Impact

You can now create invoices with decimal quantities, enabling more accurate billing for scenarios such as invoicing for accrued usage, fractional hours of service, or partial units of products.

Because `quantity` is deprecated and will eventually be removed, update your code to use `quantity_decimal` instead.

Existing integrations using the `quantity` parameter will continue to work without changes until it’s removed, but it doesn’t support decimal values. If you set `quantity_decimal`, it automatically sets the `quantity` to the same value, truncated to an integer. For example, setting `quantity_decimal` to `5.7` sets `quantity` to `5`.

A single request can set either `quantity` or `quantity_decimal`, but not both.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `quantity_decimal` | Added | [Invoice#add_lines.lines[]](/api/invoice-line-item/bulk?api-version=2026-03-25.dahlia#bulk_add_lines-lines), [Invoice#create_preview.invoice_items[]](/api/invoices/create_preview?api-version=2026-03-25.dahlia#create_invoice-invoice_items), [Invoice#update_lines.lines[]](/api/invoice-line-item/invoices/update-lines/bulk?api-version=2026-03-25.dahlia#bulk_update_lines-lines), [InvoiceItem](/api/invoiceitems/object?api-version=2026-03-25.dahlia), [InvoiceItem#create](/api/invoiceitems/create?api-version=2026-03-25.dahlia), [InvoiceItem#update](/api/invoiceitems/update?api-version=2026-03-25.dahlia), [InvoiceLineItem](/api/invoice-line-item/object?api-version=2026-03-25.dahlia), [InvoiceLineItem#update](/api/invoice-line-item/update?api-version=2026-03-25.dahlia) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `quantity_decimal` | Added | [InvoiceAddLinesParams::Line](/api/invoice-line-item/bulk?api-version=2026-03-25.dahlia#bulk_add_lines-lines), [InvoiceCreatePreviewParams::InvoiceItem](/api/invoices/create_preview?api-version=2026-03-25.dahlia#create_invoice-invoice_items), [InvoiceItem](/api/invoiceitems/object?api-version=2026-03-25.dahlia), [InvoiceItemCreateParams](/api/invoiceitems/create?api-version=2026-03-25.dahlia), [InvoiceItemUpdateParams](/api/invoiceitems/update?api-version=2026-03-25.dahlia), [InvoiceLineItem](/api/invoice-line-item/object?api-version=2026-03-25.dahlia), [InvoiceLineItemUpdateParams](/api/invoice-line-item/update?api-version=2026-03-25.dahlia), [InvoiceUpdateLinesParams::Line](/api/invoice-line-item/invoices/update-lines/bulk?api-version=2026-03-25.dahlia#bulk_update_lines-lines) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `quantity_decimal` | Added | [InvoiceAddLinesParamsLine](/api/invoice-line-item/bulk?api-version=2026-03-25.dahlia#bulk_add_lines-lines), [InvoiceCreatePreviewParamsInvoiceItem](/api/invoices/create_preview?api-version=2026-03-25.dahlia#create_invoice-invoice_items), [InvoiceItem](/api/invoiceitems/object?api-version=2026-03-25.dahlia), [InvoiceItemCreateParams](/api/invoiceitems/create?api-version=2026-03-25.dahlia), [InvoiceItemModifyParams](/api/invoiceitems/update?api-version=2026-03-25.dahlia), [InvoiceLineItem](/api/invoice-line-item/object?api-version=2026-03-25.dahlia), [InvoiceLineItemModifyParams](/api/invoice-line-item/update?api-version=2026-03-25.dahlia), [InvoiceUpdateLinesParamsLine](/api/invoice-line-item/invoices/update-lines/bulk?api-version=2026-03-25.dahlia#bulk_update_lines-lines) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `quantity_decimal` | Added | [Invoice.add_lines().$params.line](/api/invoice-line-item/bulk?api-version=2026-03-25.dahlia#bulk_add_lines-lines), [Invoice.create_preview().$params.invoice_item](/api/invoices/create_preview?api-version=2026-03-25.dahlia#create_invoice-invoice_items), [Invoice.update_lines().$params.line](/api/invoice-line-item/invoices/update-lines/bulk?api-version=2026-03-25.dahlia#bulk_update_lines-lines), [InvoiceItem](/api/invoiceitems/object?api-version=2026-03-25.dahlia), [InvoiceItem.create().$params](/api/invoiceitems/create?api-version=2026-03-25.dahlia), [InvoiceItem.update().$params](/api/invoiceitems/update?api-version=2026-03-25.dahlia), [InvoiceLineItem](/api/invoice-line-item/object?api-version=2026-03-25.dahlia), [InvoiceLineItem.update().$params](/api/invoice-line-item/update?api-version=2026-03-25.dahlia) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `quantityDecimal` | Added | [InvoiceAddLinesParams.lines[]](/api/invoice-line-item/bulk?api-version=2026-03-25.dahlia#bulk_add_lines-lines), [InvoiceCreatePreviewParams.invoice_items[]](/api/invoices/create_preview?api-version=2026-03-25.dahlia#create_invoice-invoice_items), [InvoiceItem](/api/invoiceitems/object?api-version=2026-03-25.dahlia), [InvoiceItemCreateParams](/api/invoiceitems/create?api-version=2026-03-25.dahlia), [InvoiceItemUpdateParams](/api/invoiceitems/update?api-version=2026-03-25.dahlia), [InvoiceLineItem](/api/invoice-line-item/object?api-version=2026-03-25.dahlia), [InvoiceLineItemUpdateParams](/api/invoice-line-item/update?api-version=2026-03-25.dahlia), [InvoiceUpdateLinesParams.lines[]](/api/invoice-line-item/invoices/update-lines/bulk?api-version=2026-03-25.dahlia#bulk_update_lines-lines) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `quantity_decimal` | Added | [InvoiceAddLinesParams.lines[]](/api/invoice-line-item/bulk?api-version=2026-03-25.dahlia#bulk_add_lines-lines), [InvoiceCreatePreviewParams.invoice_items[]](/api/invoices/create_preview?api-version=2026-03-25.dahlia#create_invoice-invoice_items), [InvoiceItem](/api/invoiceitems/object?api-version=2026-03-25.dahlia), [InvoiceItemCreateParams](/api/invoiceitems/create?api-version=2026-03-25.dahlia), [InvoiceItemUpdateParams](/api/invoiceitems/update?api-version=2026-03-25.dahlia), [InvoiceLineItem](/api/invoice-line-item/object?api-version=2026-03-25.dahlia), [InvoiceLineItemUpdateParams](/api/invoice-line-item/update?api-version=2026-03-25.dahlia), [InvoiceUpdateLinesParams.lines[]](/api/invoice-line-item/invoices/update-lines/bulk?api-version=2026-03-25.dahlia#bulk_update_lines-lines) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `QuantityDecimal` | Added | [InvoiceAddLinesLineParams](/api/invoice-line-item/bulk?api-version=2026-03-25.dahlia#bulk_add_lines-lines), [InvoiceCreatePreviewInvoiceItemParams](/api/invoices/create_preview?api-version=2026-03-25.dahlia#create_invoice-invoice_items), [InvoiceItem](/api/invoiceitems/object?api-version=2026-03-25.dahlia), [InvoiceItemParams](/api/invoiceitems/update?api-version=2026-03-25.dahlia), [InvoiceLineItem](/api/invoice-line-item/object?api-version=2026-03-25.dahlia), [InvoiceLineItemParams](/api/invoice-line-item/update?api-version=2026-03-25.dahlia), [InvoiceUpdateLinesLineParams](/api/invoice-line-item/invoices/update-lines/bulk?api-version=2026-03-25.dahlia#bulk_update_lines-lines) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `QuantityDecimal` | Added | [InvoiceInvoiceItemOptions](/api/invoices/create_preview?api-version=2026-03-25.dahlia#create_invoice-invoice_items), [InvoiceItem](/api/invoiceitems/object?api-version=2026-03-25.dahlia), [InvoiceItemCreateOptions](/api/invoiceitems/create?api-version=2026-03-25.dahlia), [InvoiceItemUpdateOptions](/api/invoiceitems/update?api-version=2026-03-25.dahlia), [InvoiceLineItem](/api/invoice-line-item/object?api-version=2026-03-25.dahlia), [InvoiceLineItemUpdateOptions](/api/invoice-line-item/update?api-version=2026-03-25.dahlia), [InvoiceLineOptions](/api/invoice-line-item/bulk?api-version=2026-03-25.dahlia#bulk_add_lines-lines) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-03-25.dahlia`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
