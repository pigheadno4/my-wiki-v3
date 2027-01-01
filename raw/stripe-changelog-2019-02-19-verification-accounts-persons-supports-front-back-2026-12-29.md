<!-- Source URL: https://docs.stripe.com/changelog/2019-02-19/verification-accounts-persons-supports-front-back -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Verification of accounts or persons now supports uploading both front and back sides

## What’s new

Changes the `legal_entity[verification][document]`, which is located at `individual[verification]` and `verification` in the `Person` object, to a hash.

- The `front` and `back` fields support uploading both sides of documents.
- The `details_code` field has new error types: `document_corrupt`, `document_failed_copy`, `document_failed_greyscale`, `document_failed_other`, `document_failed_test_mode`, `document_fraudulent`, `document_id_country_not_supported`, `document_id_type_not_supported`, `document_invalid`, `document_manipulated`, `document_missing_back`, `document_missing_front`, `document_not_readable`, `document_not_uploaded`, `document_photo_mismatch`, and `document_too_large`.

## Impact

This change restructures the verification document property and expands error reporting.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `verification` | Added | [AccountPerson#create](/api/persons/create?api-version=2024-06-20#create_person-verification), [AccountPerson#update](/api/persons/update?api-version=2024-06-20#update_person-verification) |
| `additional_document_back`, `document_back` | Removed | [Person.verification](/api/persons/object?api-version=2024-06-20#person_object-verification) |

| Fields | Change | From → to |
| --- | --- | --- |
| `Person.verification.additional_document` | Changed | `expandable($File) → LegalEntityPersonVerificationDocument` |
| `Person.verification.document` | Changed | `nullable(expandable($File)) → LegalEntityPersonVerificationDocument` |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `verification` | Added | [AccountPersonCreateParams](/api/persons/create?api-version=2024-06-20#create_person-verification), [AccountPersonUpdateParams](/api/persons/update?api-version=2024-06-20#update_person-verification) |
| `additional_document_back`, `document_back` | Removed | [Person::Verification](/api/persons/object?api-version=2024-06-20#person_object-verification) |

| Fields | Change | From → to |
| --- | --- | --- |
| `Person::Verification.additional_document` | Changed | `expandable($File) → LegalEntityPersonVerificationDocument` |
| `Person::Verification.document` | Changed | `nullable(expandable($File)) → LegalEntityPersonVerificationDocument` |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `verification` | Added | [AccountCreatePersonParams](/api/persons/create?api-version=2024-06-20#create_person-verification), [AccountModifyPersonParams](/api/persons/update?api-version=2024-06-20#update_person-verification) |
| `additional_document_back`, `document_back` | Removed | [Person.Verification](/api/persons/object?api-version=2024-06-20#person_object-verification) |

| Fields | Change | From → to |
| --- | --- | --- |
| `Person.Verification.additional_document` | Changed | `expandable($File) → LegalEntityPersonVerificationDocument` |
| `Person.Verification.document` | Changed | `nullable(expandable($File)) → LegalEntityPersonVerificationDocument` |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `verification` | Added | [Person.create().$params](/api/persons/create?api-version=2024-06-20#create_person-verification), [Person.update().$params](/api/persons/update?api-version=2024-06-20#update_person-verification) |
| `additional_document_back`, `document_back` | Removed | [Person.verification](/api/persons/object?api-version=2024-06-20#person_object-verification) |

| Fields | Change | From → to |
| --- | --- | --- |
| `Person.verification.additional_document` | Changed | `expandable($File) → LegalEntityPersonVerificationDocument` |
| `Person.verification.document` | Changed | `nullable(expandable($File)) → LegalEntityPersonVerificationDocument` |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `verification` | Added | [PersonCreateParams](/api/persons/create?api-version=2024-06-20#create_person-verification), [PersonUpdateParams](/api/persons/update?api-version=2024-06-20#update_person-verification) |
| `additionalDocumentBack`, `documentBack` | Removed | [Person.verification](/api/persons/object?api-version=2024-06-20#person_object-verification) |

| Fields | Change | From → to |
| --- | --- | --- |
| `Person.verification.additionalDocument` | Changed | `expandable($File) → LegalEntityPersonVerificationDocument` |
| `Person.verification.document` | Changed | `nullable(expandable($File)) → LegalEntityPersonVerificationDocument` |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `verification` | Added | [AccountCreatePersonParams](/api/persons/create?api-version=2024-06-20#create_person-verification), [AccountUpdatePersonParams](/api/persons/update?api-version=2024-06-20#update_person-verification) |
| `additional_document_back`, `document_back` | Removed | [Person.verification](/api/persons/object?api-version=2024-06-20#person_object-verification) |

| Fields | Change | From → to |
| --- | --- | --- |
| `Person.verification.additional_document` | Changed | `expandable(File) → LegalEntityPersonVerificationDocument` |
| `Person.verification.document` | Changed | `expandable(File) \| null → LegalEntityPersonVerificationDocument` |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Verification` | Added | [AccountPersonParams](/api/persons/update?api-version=2024-06-20#update_person-verification) |
| `AdditionalDocumentBack`, `DocumentBack` | Removed | [PersonVerification](/api/persons/object?api-version=2024-06-20#person_object-verification) |

| Fields | Change | From → to |
| --- | --- | --- |
| `PersonVerification.AdditionalDocument` | Changed | `expandable($File) → LegalEntityPersonVerificationDocument` |
| `PersonVerification.DetailsCode` | Changed | `string → enum` |
| `PersonVerification.Document` | Changed | `nullable(expandable($File)) → LegalEntityPersonVerificationDocument` |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Verification` | Added | [AccountPersonCreateOptions](/api/persons/create?api-version=2024-06-20#create_person-verification), [AccountPersonUpdateOptions](/api/persons/update?api-version=2024-06-20#update_person-verification) |
| `AdditionalDocumentBack`, `DocumentBack` | Removed | [Person.Verification](/api/persons/object?api-version=2024-06-20#person_object-verification) |

| Fields | Change | From → to |
| --- | --- | --- |
| `Person.Verification.AdditionalDocument` | Changed | `expandable($File) → LegalEntityPersonVerificationDocument` |
| `Person.Verification.Document` | Changed | `nullable(expandable($File)) → LegalEntityPersonVerificationDocument` |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2019-02-19`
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
