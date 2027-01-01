<!-- Source URL: https://docs.stripe.com/changelog/clover/2025-10-29/accounts-verification-data-error -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds new error code for missing verification data from connected accounts

## What’s new

This change adds `verification_data_not_found` as a new error code in the [requirements.errors](https://docs.stripe.com/api/accounts/object.md?api-version=2025-10-29.preview#account_object-requirements-errors-code) array for [Accounts](https://docs.stripe.com/api/accounts/object.md?api-version=2025-10-29.preview).

This indicates that we were unable to look up some data based on the information entered about a connected account.

## Why is this a breaking change?

This is a breaking change because it adds a new enum value, `verification_data_not_found`, to the requirements [error code enumeration](https://docs.stripe.com/api/accounts/object.md?api-version=2025-10-29.preview#account_object-requirements-errors-code) list.

If your integration validates against a fixed set of expected error codes, you might need to update your error handling to account for this new value. Learn more about [error handling best practices](https://docs.stripe.com/error-handling.md).

## Impact

We generate this error code when Stripe couldn’t find information about a business or person using the provided data. For example, we couldn’t find a registered business given a tax ID and legal entity name. This can happen because the information isn’t available or because the provided data was incorrectly entered. Before proceeding, you need to first confirm that the data you provided is correct. If the data is correct and isn’t available in a registry, alternative verification methods are always provided.

When this error code is present, prompt your connected accounts to confirm the information they have already entered.

## Changes

#### REST API

| Value | Change | Enums |
| --- | --- | --- |
| `verification_data_not_found` | Added | [BankAccount.future_requirements.errors[]](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-future_requirements-errors-code), [BankAccount.requirements.errors[]](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-requirements-errors-code), [Account.future_requirements.errors[]](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-future_requirements-errors-code), [Account.requirements.errors[]](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-requirements-errors-code), [Capability.future_requirements.errors[]](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-future_requirements-errors-code), [Capability.requirements.errors[]](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-requirements-errors-code), [Person.future_requirements.errors[]](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-future_requirements-errors-code), [Person.requirements.errors[]](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-requirements-errors-code) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Value | Change | Enums |
| --- | --- | --- |
| `verification_data_not_found` | Added | [BankAccount.FutureRequirement.Error](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-future_requirements-errors-code), [BankAccount.Requirement.Error](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-requirements-errors-code), [Account.FutureRequirement.Error](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-future_requirements-errors-code), [Account.Requirement.Error](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-requirements-errors-code), [Capability.FutureRequirement.Error](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-future_requirements-errors-code), [Capability.Requirement.Error](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-requirements-errors-code), [Person.FutureRequirement.Error](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-future_requirements-errors-code), [Person.Requirement.Error](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-requirements-errors-code) |

#### PHP

| Value | Change | Enums |
| --- | --- | --- |
| `verification_data_not_found` | Added | [BankAccount.future_requirements.errors[]](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-future_requirements-errors-code), [BankAccount.requirements.errors[]](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-requirements-errors-code), [Account.future_requirements.errors[]](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-future_requirements-errors-code), [Account.requirements.errors[]](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-requirements-errors-code), [Capability.future_requirements.errors[]](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-future_requirements-errors-code), [Capability.requirements.errors[]](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-requirements-errors-code), [Person.future_requirements.errors[]](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-future_requirements-errors-code), [Person.requirements.errors[]](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-requirements-errors-code) |

#### Java

This change doesn’t affect the Java SDK.

#### Node.js

| Value | Change | Enums |
| --- | --- | --- |
| `verification_data_not_found` | Added | [Account.future_requirements.errors[]](/api/accounts/object?api-version=2025-10-29.preview#account_object-future_requirements-errors-code), [Account.requirements.errors[]](/api/accounts/object?api-version=2025-10-29.preview#account_object-requirements-errors-code), [BankAccount.future_requirements.errors[]](/api/accounts/object?api-version=2025-10-29.preview#account_object-future_requirements-errors-code), [BankAccount.requirements.errors[]](/api/accounts/object?api-version=2025-10-29.preview#account_object-requirements-errors-code), [Capability.future_requirements.errors[]](/api/accounts/object?api-version=2025-10-29.preview#account_object-future_requirements-errors-code), [Capability.requirements.errors[]](/api/accounts/object?api-version=2025-10-29.preview#account_object-requirements-errors-code), [Person.future_requirements.errors[]](/api/accounts/object?api-version=2025-10-29.preview#account_object-future_requirements-errors-code), [Person.requirements.errors[]](/api/accounts/object?api-version=2025-10-29.preview#account_object-requirements-errors-code) |

#### Go

| Value | Change | Enums |
| --- | --- | --- |
| `verification_data_not_found` | Added | [BankAccountFutureRequirementsErrors](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-future_requirements-errors-Code), [BankAccountRequirementsErrors](/api/customer_bank_accounts/object?api-version=2025-10-29.preview#bank_account_object-requirements-errors-Code) |

#### .NET

This change doesn’t affect the .NET SDK.

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-10-29.preview`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v17.2.0-beta.1](https://github.com/stripe/stripe-ruby/releases/tag/v17.2.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v13.2.0b1](https://github.com/stripe/stripe-python/releases/tag/v13.2.0b1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v18.2.0-beta.1](https://github.com/stripe/stripe-php/releases/tag/v18.2.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v30.2.0-beta.1](https://github.com/stripe/stripe-java/releases/tag/v30.2.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v19.3.0-beta.1](https://github.com/stripe/stripe-node/releases/tag/v19.3.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v83.1.0-beta.3](https://github.com/stripe/stripe-go/releases/tag/v83.1.0-beta.3)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v49.2.0-beta.1](https://github.com/stripe/stripe-dotnet/releases/tag/v49.2.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds support for using Accounts v2 payment method billing details for Stripe Tax location](https://docs.stripe.com/changelog/clover/2025-10-29/payment-method-location-source.md)
- [Adds the ability to attest to the authorized company representative for Accounts v2](https://docs.stripe.com/changelog/clover/2025-10-29/v2-representative-declaration.md)
- [Adds support for retrieving and listing closed v2 Accounts](https://docs.stripe.com/changelog/clover/2025-10-29/return-closed-v2-accounts.md)
