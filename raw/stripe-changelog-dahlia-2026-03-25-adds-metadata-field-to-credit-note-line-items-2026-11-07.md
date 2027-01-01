<!-- Source URL: https://docs.stripe.com/changelog/dahlia/2026-03-25/adds-metadata-field-to-credit-note-line-items -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds metadata property to credit note line items

## What’s new

Adds the ability to attach key-value pairs to individual line items using the new [metadata](https://docs.stripe.com/api/credit_notes/line_item.md?api-version=2026-03-25.dahlia#credit_note_line_item_object-metadata) property of the [Credit Note Line Item](https://docs.stripe.com/api/credit_notes/line_item.md?api-version=2026-03-25.dahlia) object.

When you [create](https://docs.stripe.com/api/credit_notes/create.md?api-version=2026-03-25.dahlia) or [preview](https://docs.stripe.com/api/credit_notes/preview.md?api-version=2026-03-25.dahlia) a credit note, you can now specify [metadata](https://docs.stripe.com/api/credit_notes/create.md?api-version=2026-03-25.dahlia#create_credit_note-lines-metadata) for each line item in the `lines` parameter. The API stores this metadata as part of the resulting Credit Note Line Item object and returns it when you retrieve the credit note or its line items.

The metadata property can contain up to 50 keys, with key names of up to 40 characters and values of up to 500 characters.

## Impact

You can now attach custom information to individual credit note line items for internal tracking, reporting, and business logic. For example, you can use metadata to store internal product codes, department information, or other business-specific data that helps you categorize and analyze credit note line items.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `metadata` | Added | [CreditNote#create.lines[]](/api/credit_notes/create?api-version=2026-03-25.dahlia#create_credit_note-lines), [CreditNote#preview.lines[]](/api/credit_notes/preview?api-version=2026-03-25.dahlia#preview_credit_note-lines), [CreditNote#preview_lines.lines[]](/api/credit_notes/preview_lines?api-version=2026-03-25.dahlia#credit_note_preview_lines-lines), [CreditNoteLineItem](/api/credit_notes/line_item?api-version=2026-03-25.dahlia) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `metadata` | Added | [CreditNoteCreateParams::Line](/api/credit_notes/create?api-version=2026-03-25.dahlia#create_credit_note-lines), [CreditNoteLineItem](/api/credit_notes/line_item?api-version=2026-03-25.dahlia), [CreditNoteListPreviewLineItemsParams::Line](/api/credit_notes/preview_lines?api-version=2026-03-25.dahlia#credit_note_preview_lines-lines), [CreditNotePreviewParams::Line](/api/credit_notes/preview?api-version=2026-03-25.dahlia#preview_credit_note-lines) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `metadata` | Added | [CreditNoteCreateParamsLine](/api/credit_notes/create?api-version=2026-03-25.dahlia#create_credit_note-lines), [CreditNoteLineItem](/api/credit_notes/line_item?api-version=2026-03-25.dahlia), [CreditNotePreviewLinesParamsLine](/api/credit_notes/preview_lines?api-version=2026-03-25.dahlia#credit_note_preview_lines-lines), [CreditNotePreviewParamsLine](/api/credit_notes/preview?api-version=2026-03-25.dahlia#preview_credit_note-lines) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `metadata` | Added | [CreditNote.create().$params.line](/api/credit_notes/create?api-version=2026-03-25.dahlia#create_credit_note-lines), [CreditNote.preview().$params.line](/api/credit_notes/preview?api-version=2026-03-25.dahlia#preview_credit_note-lines), [CreditNote.preview_lines().$params.line](/api/credit_notes/preview_lines?api-version=2026-03-25.dahlia#credit_note_preview_lines-lines), [CreditNoteLineItem](/api/credit_notes/line_item?api-version=2026-03-25.dahlia) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `metadata` | Added | [CreditNoteCreateParams.lines[]](/api/credit_notes/create?api-version=2026-03-25.dahlia#create_credit_note-lines), [CreditNoteLineItem](/api/credit_notes/line_item?api-version=2026-03-25.dahlia), [CreditNotePreviewLinesParams.lines[]](/api/credit_notes/preview_lines?api-version=2026-03-25.dahlia#credit_note_preview_lines-lines), [CreditNotePreviewParams.lines[]](/api/credit_notes/preview?api-version=2026-03-25.dahlia#preview_credit_note-lines) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `metadata` | Added | [CreditNoteCreateParams.lines[]](/api/credit_notes/create?api-version=2026-03-25.dahlia#create_credit_note-lines), [CreditNoteLineItem](/api/credit_notes/line_item?api-version=2026-03-25.dahlia), [CreditNotePreviewLinesParams.lines[]](/api/credit_notes/preview_lines?api-version=2026-03-25.dahlia#credit_note_preview_lines-lines), [CreditNotePreviewParams.lines[]](/api/credit_notes/preview?api-version=2026-03-25.dahlia#preview_credit_note-lines) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Metadata` | Added | [CreditNoteLineItem](/api/credit_notes/line_item?api-version=2026-03-25.dahlia), [CreditNoteLineParams](/api/credit_notes/create?api-version=2026-03-25.dahlia#create_credit_note-lines), [CreditNotePreviewLineParams](/api/credit_notes/preview?api-version=2026-03-25.dahlia#preview_credit_note-lines), [CreditNotePreviewLinesLineParams](/api/credit_notes/preview_lines?api-version=2026-03-25.dahlia#credit_note_preview_lines-lines) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Metadata` | Added | [CreditNoteLineItem](/api/credit_notes/line_item?api-version=2026-03-25.dahlia), [CreditNoteLineOptions](/api/credit_notes/create?api-version=2026-03-25.dahlia#create_credit_note-lines) |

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
