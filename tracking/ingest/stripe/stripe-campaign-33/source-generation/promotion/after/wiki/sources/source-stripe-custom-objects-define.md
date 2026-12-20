---
title: "Defining Stripe Custom Objects"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/custom-objects/define"
raw_files:
  - "stripe-custom-objects-define-2026-11-07.md"
tags: [stripe, custom-objects, stripe-apps, schema]
---

## November 2026 defining Stripe custom objects

The November 7 [[stripe|Stripe]] guide describes flat, typed TypeScript object definitions packaged in a Stripe app. Stripe validates types and the supported annotations when creating or updating a record. Use references to relate objects. There is no generic `number` field type. `Integer` is a JSON number from −1,000,000 to 1,000,000, `Decimal` is a string with up to 12 fractional digits, and `Date` is UTC ISO 8601 with exactly three fractional digits. Arrays are ordered, contain a single type, and have up to 100 items. [Field types](../../raw/stripe-custom-objects-define-2026-11-07.md#L9-L26)

### Display, names and validation

- Mark exactly one non-array field `@primaryField` and at most one non-array field `@secondaryField`. Use the comment's first line for the description. The build rejects `@description`. Write `@defaultValue` as JSON; it applies when creating a record without the field.
- Field API names default from camelCase to snake case, with `@apiName` as an override. Object/field API names are limited to 40/64 characters, respectively. They start lowercase, end with a letter or digit, and disallow consecutive underscores, reserved words, and Stripe SDK names.
- Supported validators include numeric bounds, string length, array size and uniqueness, and minor-unit bounds for monetary amounts. String `@pattern` is unenforced. Upload fails for out-of-bounds Integer defaults or validator values. Loosening a numeric bound is allowed, while tightening or adding a validator to an existing field is restricted by version rules.

[Annotations and validators](../../raw/stripe-custom-objects-define-2026-11-07.md#L28-L57) · [Naming rules](../../raw/stripe-custom-objects-define-2026-11-07.md#L97-L109)

### References, storage and versioning

Each `Ref<T>` targets one Stripe object type or one custom object type in the same app. Requests supply type and ID. A read adds a retrieval URL. Stripe does not check whether the object exists, and deletion of the target leaves referencing records unchanged. The guide lists explicit unsupported types, including Refund, PaymentMethod, Person, Tax ID, Customer Balance Transaction, and Transfer Reversal. [References](../../raw/stripe-custom-objects-define-2026-11-07.md#L111-L150)

Monetary amounts pair a minor-unit amount string with lowercase currency. A missing optional array returns `null`. Updating an array replaces the whole list, and item-level and array-level validators apply at their own levels. Stripe indexes each field. The guide excludes sensitive data such as card or bank details, government IDs, passwords and API keys from the intended storage. Upload an app to register or change definitions. Changed definitions publish a new version. Stripe blocks changes such as changing field type, while existing integrations keep their chosen earlier version until updated. [Formats, data and publication](../../raw/stripe-custom-objects-define-2026-11-07.md#L152-L168)

## Related Pages

- [[stripe-apps#Application Model]]
- [[source-stripe-custom-objects#November 2026 Stripe custom objects overview]]
- [[source-stripe-custom-objects-records#November 2026 Stripe custom object records]]
- [[source-stripe-custom-objects-versioning#November 2026 Stripe custom object schema versioning]]

## Raw Sources

- [[raw/stripe-custom-objects-define-2026-11-07|Custom objects schema definition guide]]
