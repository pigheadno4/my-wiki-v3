<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/enable-proof-of-registration-submission-upon-account-creation -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for proof of registration when creating v1 Accounts

## What’s new

Adds the [documents.proof_of_registration](https://docs.stripe.com/api/accounts/create.md?api-version=2026-12-16.endive#create_account-documents-proof_of_registration) parameter to [create Account](https://docs.stripe.com/api/accounts/create.md?api-version=2026-12-16.endive). Use it to submit a connected account’s proof of registration in the same request that creates the `Account`.

This parameter is similar to the [documents.proof_of_registration](https://docs.stripe.com/api/accounts/update.md?api-version=2026-12-16.endive#update_account-documents-proof_of_registration) parameter for updating an `Account`. [Upload the document](https://docs.stripe.com/file-upload.md) before creating the `Account`, then pass the `File` ID in `documents.proof_of_registration.files` when you create the `Account`. However, you can’t provide `documents.proof_of_registration.signer.person`, because the `Person` doesn’t exist yet.

## Impact

You can now provide `documents.proof_of_registration.files` when you create a v1 `Account`, instead of having to make a separate request to [update the Account](https://docs.stripe.com/api/accounts/update.md?api-version=2026-12-16.endive#update_account-documents-proof_of_registration).

However, if you need to provide a signer, you still have to update the `Account`, because the `Person` doesn’t exist yet when you create the `Account`.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `proof_of_registration` | Added | [Account#create.documents](/api/accounts/create?api-version=2026-12-16.endive#create_account-documents) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `proof_of_registration` | Added | [AccountCreateParams::Document](/api/accounts/create?api-version=2026-12-16.endive#create_account-documents) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `proof_of_registration` | Added | [AccountCreateParamsDocument](/api/accounts/create?api-version=2026-12-16.endive#create_account-documents) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `proof_of_registration` | Added | [Account.create().$params.document](/api/accounts/create?api-version=2026-12-16.endive#create_account-documents) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `proofOfRegistration` | Added | [AccountCreateParams.documents](/api/accounts/create?api-version=2026-12-16.endive#create_account-documents) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `proof_of_registration` | Added | [AccountCreateParams.documents](/api/accounts/create?api-version=2026-12-16.endive#create_account-documents) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ProofOfRegistration` | Added | [AccountDocumentsParams](/api/accounts/create?api-version=2026-12-16.endive#create_account-documents) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ProofOfRegistration` | Added | [AccountDocumentsOptions](/api/accounts/create?api-version=2026-12-16.endive#create_account-documents) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-12-16.endive`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v22.0.0](https://github.com/stripe/stripe-ruby/releases/tag/v22.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.2.0](https://github.com/stripe/stripe-python/releases/tag/v17.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v24.0.0](https://github.com/stripe/stripe-php/releases/tag/v24.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v35.0.0](https://github.com/stripe/stripe-java/releases/tag/v35.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.3.0](https://github.com/stripe/stripe-node/releases/tag/v23.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.3.0](https://github.com/stripe/stripe-go/releases/tag/v87.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.3.0](https://github.com/stripe/stripe-dotnet/releases/tag/v53.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds settlement currency management to the Balance Settings API](https://docs.stripe.com/changelog/endive/2026-12-16/settlement-currency-management-via-balance-settings-ga.md)
- [Adds reject and unreject methods to Accounts v2](https://docs.stripe.com/changelog/endive/2026-12-16/v2-reject-unreject-apis.md)
- [Adds support for non-controlled connected accounts in the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-12-16/non-controlled-accounts-in-accounts-v2.md)
- [Makes the Signals API generally available](https://docs.stripe.com/changelog/endive/2026-12-16/account-signals-api.md)
