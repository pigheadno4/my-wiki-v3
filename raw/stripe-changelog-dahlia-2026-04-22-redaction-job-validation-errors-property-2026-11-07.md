<!-- Source URL: https://docs.stripe.com/changelog/dahlia/2026-04-22/redaction-job-validation-errors-property -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds validation errors property to the Redaction Job object

## What’s new

Adds the [validation_errors](https://docs.stripe.com/api/privacy/redaction-job/object.md?api-version=2026-04-22.preview#privacy_redaction_job_object-validation_errors) property to the [Redaction Job](https://docs.stripe.com/api/privacy/redaction-job.md?api-version=2026-04-22.preview) object. This property provides inline access to the first 10 validation errors for the current validation attempt. It returns a list object containing validation error details, pagination information, and a URL to retrieve the full list of validation errors.

The `validation_errors` property includes:

- `data`: An array of [RedactionJobValidationError](https://docs.stripe.com/api/privacy/redaction-job-validation-error.md?api-version=2026-04-22.preview) objects representing the first 10 validation errors
- `has_more`: A Boolean indicating whether additional validation errors exist beyond the first 10
- `object`: Always set to “list” to indicate this is a list object
- `url`: The API endpoint URL to paginate through the complete list of validation errors

## Impact

You can now access validation errors directly from the Redaction Job object without making a separate API call to [list all validation errors](https://docs.stripe.com/api/privacy/redaction-job-validation-error/list.md?api-version=2026-04-22.preview). This reduces the number of API requests needed when checking for validation issues during redaction job processing. If more than 10 validation errors exist, use the [list validation errors](https://docs.stripe.com/api/privacy/redaction-job-validation-error/list.md?api-version=2026-04-22.preview) endpoint with the provided URL to retrieve the complete list.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `validation_errors` | Added | [Privacy.RedactionJob](/api/privacy/redaction-job/object?api-version=2026-04-22.preview#privacy_redaction_job_object) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `validation_errors` | Added | [Privacy::RedactionJob](/api/privacy/redaction-job/object?api-version=2026-04-22.preview#privacy_redaction_job_object) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `validation_errors` | Added | [Privacy.RedactionJob](/api/privacy/redaction-job/object?api-version=2026-04-22.preview#privacy_redaction_job_object) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `validation_errors` | Added | [Privacy.RedactionJob](/api/privacy/redaction-job/object?api-version=2026-04-22.preview#privacy_redaction_job_object) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `validationErrors` | Added | [privacy.RedactionJob](/api/privacy/redaction-job/object?api-version=2026-04-22.preview#privacy_redaction_job_object) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `validation_errors` | Added | [Privacy.RedactionJob](/api/privacy/redaction-job/object?api-version=2026-04-22.preview#privacy_redaction_job_object) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ValidationErrors` | Added | [PrivacyRedactionJob](/api/privacy/redaction-job/object?api-version=2026-04-22.preview#privacy_redaction_job_object) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ValidationErrors` | Added | [Privacy.RedactionJob](/api/privacy/redaction-job/object?api-version=2026-04-22.preview#privacy_redaction_job_object) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-04-22.preview`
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
