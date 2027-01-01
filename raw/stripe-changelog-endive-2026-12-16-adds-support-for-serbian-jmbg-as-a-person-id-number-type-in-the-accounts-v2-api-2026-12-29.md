<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/adds-support-for-serbian-jmbg-as-a-person-id-number-type-in-the-accounts-v2-api -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for Serbian JMBG as an ID number type in the Accounts v2 and Persons v2 APIs

## What’s new

Adds `rs_jmbg` as an individual identifier type for the Accounts v2 API and Persons v2 API. This value represents Serbia’s Unique Master Citizen Number (JMBG), a 13-digit personal identification number.

You can provide a JMBG as the `value` and `rs_jmbg` as the `type` in the `identity.individual.id_numbers` parameter when you [create](https://docs.stripe.com/api/v2/core/accounts/create.md?api-version=2026-12-16.endive#v2_create_accounts-identity-individual-id_numbers) or [update](https://docs.stripe.com/api/v2/core/accounts/update.md?api-version=2026-12-16.endive#v2_update_accounts-identity-individual-id_numbers) a v2 Account or [create](https://docs.stripe.com/api/v2/core/account-tokens/create.md?api-version=2026-12-16.endive#v2_create_account_tokens-identity-individual-id_numbers) a v2 Account Token. You can also provide them in the `id_numbers` parameter when you [create](https://docs.stripe.com/api/v2/core/persons/create.md?api-version=2026-12-16.endive#v2_create_persons-id_numbers) or [update](https://docs.stripe.com/api/v2/core/persons/update.md?api-version=2026-12-16.endive#v2_update_persons-id_numbers) a v2 Person or [create](https://docs.stripe.com/api/v2/core/person-tokens/create.md?api-version=2026-12-16.endive#v2_create_person_tokens-id_numbers) a v2 Person Token.

## Impact

If your integration onboards Serbian individuals using the [Accounts v2 API](https://docs.stripe.com/connect/accounts-v2.md), you can collect the full 13-digit JMBG directly as a dedicated ID number type instead of relying on other identifier fields.

## Changes

#### REST API

| Value | Change | Enums |
| --- | --- | --- |
| `rs_jmbg` | Added | [V2.Core.Account.identity.individual.id_numbers[].type](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-identity-individual-id_numbers-type), [V2.Core.AccountPerson.id_numbers[].type](/api/v2/core/persons/object?api-version=2026-12-16.endive#v2_person_object-id_numbers-type), [V2.Core.AccountToken#create.identity.individual.id_numbers[].type](/api/v2/core/account-tokens/create?api-version=2026-12-16.endive#v2_create_account_tokens-identity-individual-id_numbers-type), [V2.Core.Account#create.identity.individual.id_numbers[].type](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-identity-individual-id_numbers-type), [V2.Core.Account#update.identity.individual.id_numbers[].type](/api/v2/core/accounts/update?api-version=2026-12-16.endive#v2_update_accounts-identity-individual-id_numbers-type), [V2.Core.AccountPersonToken#create.id_numbers[].type](/api/v2/core/person-tokens/create?api-version=2026-12-16.endive#v2_create_person_tokens-id_numbers-type), [V2.Core.AccountPerson#create.id_numbers[].type](/api/v2/core/persons/create?api-version=2026-12-16.endive#v2_create_persons-id_numbers-type), [V2.Core.AccountPerson#update.id_numbers[].type](/api/v2/core/persons/update?api-version=2026-12-16.endive#v2_update_persons-id_numbers-type) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Value | Change | Enums |
| --- | --- | --- |
| `rs_jmbg` | Added | [V2.Core.Account.Identity.Individual.IdNumber.type](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-identity-individual-id_numbers-type), [V2.Core.AccountPerson.IdNumber.type](/api/v2/core/persons/object?api-version=2026-12-16.endive#v2_person_object-id_numbers-type), [v2.core.AccountTokenCreateParamsIdentityIndividualIdNumber.type](/api/v2/core/account-tokens/create?api-version=2026-12-16.endive#v2_create_account_tokens-identity-individual-id_numbers-type), [v2.core.AccountCreateParamsIdentityIndividualIdNumber.type](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-identity-individual-id_numbers-type), [v2.core.AccountModifyParamsIdentityIndividualIdNumber.type](/api/v2/core/accounts/update?api-version=2026-12-16.endive#v2_update_accounts-identity-individual-id_numbers-type), [v2.core.AccountPersonTokenCreateParamsIdNumber.type](/api/v2/core/person-tokens/create?api-version=2026-12-16.endive#v2_create_person_tokens-id_numbers-type), [v2.core.AccountPersonCreateParamsIdNumber.type](/api/v2/core/persons/create?api-version=2026-12-16.endive#v2_create_persons-id_numbers-type), [v2.core.AccountPersonModifyParamsIdNumber.type](/api/v2/core/persons/update?api-version=2026-12-16.endive#v2_update_persons-id_numbers-type) |

#### PHP

| Value | Change | Enums |
| --- | --- | --- |
| `rs_jmbg` | Added | [V2.Core.Account.identity.individual.id_numbers[].type](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-identity-individual-id_numbers-type), [V2.Core.AccountPerson.id_numbers[].type](/api/v2/core/persons/object?api-version=2026-12-16.endive#v2_person_object-id_numbers-type) |

#### Java

| Value | Change | Enums |
| --- | --- | --- |
| `rs_jmbg` | Added | [v2.core.AccountTokenCreateParams.identity.individual.id_numbers[].type](/api/v2/core/account-tokens/create?api-version=2026-12-16.endive#v2_create_account_tokens-identity-individual-id_numbers-type), [v2.core.AccountCreateParams.identity.individual.id_numbers[].type](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-identity-individual-id_numbers-type), [v2.core.AccountUpdateParams.identity.individual.id_numbers[].type](/api/v2/core/accounts/update?api-version=2026-12-16.endive#v2_update_accounts-identity-individual-id_numbers-type), [v2.core.AccountPersonTokenCreateParams.id_numbers[].type](/api/v2/core/person-tokens/create?api-version=2026-12-16.endive#v2_create_person_tokens-id_numbers-type), [v2.core.AccountPersonCreateParams.id_numbers[].type](/api/v2/core/persons/create?api-version=2026-12-16.endive#v2_create_persons-id_numbers-type), [v2.core.AccountPersonUpdateParams.id_numbers[].type](/api/v2/core/persons/update?api-version=2026-12-16.endive#v2_update_persons-id_numbers-type) |

#### Node.js

| Value | Change | Enums |
| --- | --- | --- |
| `rs_jmbg` | Added | [V2.Core.Account.identity.individual.id_numbers[].type](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-identity-individual-id_numbers-type), [V2.Core.AccountPerson.id_numbers[].type](/api/v2/core/persons/object?api-version=2026-12-16.endive#v2_person_object-id_numbers-type), [V2.Core.AccountTokenCreateParams.identity.individual.id_numbers[].type](/api/v2/core/account-tokens/create?api-version=2026-12-16.endive#v2_create_account_tokens-identity-individual-id_numbers-type), [V2.Core.AccountCreateParams.identity.individual.id_numbers[].type](/api/v2/core/accounts/create?api-version=2026-12-16.endive#v2_create_accounts-identity-individual-id_numbers-type), [V2.Core.AccountUpdateParams.identity.individual.id_numbers[].type](/api/v2/core/accounts/update?api-version=2026-12-16.endive#v2_update_accounts-identity-individual-id_numbers-type), [V2.Core.AccountPersonTokenCreateParams.id_numbers[].type](/api/v2/core/person-tokens/create?api-version=2026-12-16.endive#v2_create_person_tokens-id_numbers-type), [V2.Core.AccountPersonCreateParams.id_numbers[].type](/api/v2/core/persons/create?api-version=2026-12-16.endive#v2_create_persons-id_numbers-type), [V2.Core.AccountPersonUpdateParams.id_numbers[].type](/api/v2/core/persons/update?api-version=2026-12-16.endive#v2_update_persons-id_numbers-type) |

#### Go

| Value | Change | Enums |
| --- | --- | --- |
| `rs_jmbg` | Added | [V2CoreAccountIdentityIndividualIdNumber.Type](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-identity-individual-id_numbers-Type), [V2CoreAccountPersonIdNumber.Type](/api/v2/core/persons/object?api-version=2026-12-16.endive#v2_person_object-id_numbers-Type) |

#### .NET

This change doesn’t affect the .NET SDK.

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
