<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-09-30/clear-invoicing-rules-on-invoice-items -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds the ability to clear invoicing rules on Invoice Items

## What’s new

Adds the [invoicing_rules](https://docs.stripe.com/api/invoiceitems/update.md?api-version=2026-09-30.endive#update_invoiceitem-invoicing_rules) parameter to the [update Invoice Item](https://docs.stripe.com/api/invoiceitems/update.md?api-version=2026-09-30.endive) method. You can pass an empty string to this parameter to remove all previously defined invoicing rules from a pending Invoice Item, making it immediately eligible for invoicing. Setting `invoicing_rules` to any non-empty value isn’t supported.

Invoicing rules are used to [defer subscription credit prorations](https://docs.stripe.com/billing/subscriptions/credit-proration-deferral.md). The [invoicing_rules](https://docs.stripe.com/api/invoiceitems/object.md?api-version=2026-09-30.endive#invoiceitem_object-invoicing_rules) property on the [Invoice Item](https://docs.stripe.com/api/invoiceitems/object.md?api-version=2026-09-30.endive) object contains the rules that control when an Invoice Item is eligible for invoicing. After you clear the rules, the property returns an empty array.

## Impact

If your integration creates Invoice Items that have invoicing rules applied (for example, credit proration items with a `defer_until_credited_items_resolved` rule), you can remove those rules by passing `invoicing_rules=""` in an [update Invoice Item](https://docs.stripe.com/api/invoiceitems/update.md?api-version=2026-09-30.endive) request. You can only clear rules on Invoice Items that are not yet attached to an invoice—attempting to clear rules on an attached item returns a `400` error.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `invoicing_rules` | Added | [InvoiceItem#update](/api/invoiceitems/update?api-version=2026-09-30.endive#update_invoiceitem) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `invoicing_rules` | Added | [InvoiceItemUpdateParams](/api/invoiceitems/update?api-version=2026-09-30.endive#update_invoiceitem) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `invoicing_rules` | Added | [InvoiceItemModifyParams](/api/invoiceitems/update?api-version=2026-09-30.endive#update_invoiceitem) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `invoicing_rules` | Added | [InvoiceItem.update().$params](/api/invoiceitems/update?api-version=2026-09-30.endive#update_invoiceitem) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `invoicingRules` | Added | [InvoiceItemUpdateParams](/api/invoiceitems/update?api-version=2026-09-30.endive#update_invoiceitem) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `invoicing_rules` | Added | [InvoiceItemUpdateParams](/api/invoiceitems/update?api-version=2026-09-30.endive#update_invoiceitem) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `InvoicingRules` | Added | [InvoiceItemParams](/api/invoiceitems/update?api-version=2026-09-30.endive#update_invoiceitem) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `InvoicingRules` | Added | [InvoiceItemUpdateOptions](/api/invoiceitems/update?api-version=2026-09-30.endive#update_invoiceitem) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-09-30.endive`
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

## Related changes

- [Unifies the billing cycle anchor format across Subscriptions and Invoices](https://docs.stripe.com/changelog/endive/2026-09-30/polymorphic-billing-cycle-anchor.md)
- [Adds invoicing rules to Invoice Items](https://docs.stripe.com/changelog/endive/2026-09-30/invoicing-rules-for-invoice-items.md)
- [Adds reference and company details parameters for Billie](https://docs.stripe.com/changelog/endive/2026-09-30/reference-and-company-details-billie.md)
- [Adds proration details for Invoice Items using classic billing mode](https://docs.stripe.com/changelog/endive/2026-09-30/invoice-items-proration-details.md)
- [Makes trial offers generally available](https://docs.stripe.com/changelog/endive/2026-09-30/trial-offer-ga.md)
- [Adds detailed status to explain why an invoice is uncollectible](https://docs.stripe.com/changelog/endive/2026-09-30/invoice-uncollectible-status-detail.md)
- [Adds support for scheduling Subscription cancellation as part of pending update](https://docs.stripe.com/changelog/endive/2026-09-30/scheduled-subscription-cancellation.md)
- [Adds the ability to pause and resume Subscriptions on demand](https://docs.stripe.com/changelog/endive/2026-09-30/pause-subscription.md)
- [Adds the Feedback Options API](https://docs.stripe.com/changelog/endive/2026-09-30/feedback-options-api.md)
