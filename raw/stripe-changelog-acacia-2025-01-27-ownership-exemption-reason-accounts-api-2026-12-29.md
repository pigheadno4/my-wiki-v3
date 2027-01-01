<!-- Source URL: https://docs.stripe.com/changelog/acacia/2025-01-27/ownership-exemption-reason-accounts-api -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for ownership exemption reason to the Accounts API

## What’s new

Adds the `ownership_exemption_reason` parameter to the [company](https://docs.stripe.com/api/accounts/update.md?api-version=2025-01-27.acacia#update_account-company) field of the [Accounts](https://docs.stripe.com/api/accounts/object.md?api-version=2025-01-27.acacia) resource.

[Ultimate beneficial owners](https://support.stripe.com/questions/beneficial-owner-and-director-definitions) are persons that, directly or indirectly, own a significant share and/or exercise significant control over your business. These persons are usually represented as [owners](https://docs.stripe.com/api/persons/object.md?api-version=2025-01-27.acacia#person_object-relationship-owner), [directors](https://docs.stripe.com/api/persons/object.md?api-version=2025-01-27.acacia#person_object-relationship-director), or [executives](https://docs.stripe.com/api/persons/object.md?api-version=2025-01-27.acacia#person_object-relationship-executive) on a Stripe account.

To fulfill [Know Your Customer](https://support.stripe.com/questions/know-your-customer-obligations) (KYC) requirements, Stripe can [collect, match, and verify](https://support.stripe.com/questions/company-beneficial-ownership-and-director-requirement) the ultimate beneficial owners for a business. Some businesses might qualify for an exception to the standard process for collecting and verifying ultimate beneficial owners. When businesses qualify for an exception, they can submit an *ownership exemption reason* that resolves ultimate beneficial ownership requirements and verifications from their account.

After you submit an ownership exemption reason, Stripe verifies the exemption reason in lieu of verifying the ultimate beneficial owners on the account. Stripe might reach out to either the account or the platform to collect additional documentation to complete this verification.

Stripe currently supports two ownership exemption reasons:

- `qualified_entity_exceeds_ownership_threshold`: A qualified entity or set of qualified entities own a significant share of the account’s business.
- `qualifies_as_financial_institution`: The account qualifies as a financial institution.

```curl
curl https://api.stripe.com/v1/accounts/{{CONNECTED_ACCOUNT_ID}}/ \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "company[ownership_exemption_reason]=qualified_entity_exceeds_ownership_threshold"
```

The ownership exemption reason isn’t supported in all countries. Accounts that can use this process receive the `ownership_exemption_reason` requirement in their [requirements](https://docs.stripe.com/api/accounts/object.md?api-version=2025-01-27.acacia#account_object-requirements) field. If verification of the ownership exemption reason fails, the account receives the `verification_rejected_ownership_exemption_reason` [error code](https://docs.stripe.com/api/accounts/object.md?api-version=2025-01-27.acacia#account_object-requirements-errors) on the requirement and must complete the standard process for ultimate beneficial ownership verification.

If providing an ownership exemption reason is supported, you  see country-specific guidelines with supported reasons and their definitions.

For example, in Singapore qualified entities are defined as government entities, public companies, and financial institutions. The ownership threshold is defined as 75%.

For an account in Singapore to declare that a qualified entity exceeds ownership threshold, one or more government entities, public companies, or financial institutions must own 75% or more of the account’s company.

## Impact

You can use the ownership exemption reason field to declare that your connected account qualifies for an exception to the standard process for ultimate beneficial ownership verification. This removes requirements and verifications for ultimate beneficial owners and triggers a verification based on the ownership exemption reason instead.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `ownership_exemption_reason` | Added | [Account#create.company](/api/accounts/create?api-version=2025-01-27.acacia#create_account-company), [Account#update.company](/api/accounts/update?api-version=2025-01-27.acacia#update_account-company), [Account.company](/api/accounts/object?api-version=2025-01-27.acacia#account_object-company), [Token#create.account.company](/api/tokens/create_account?api-version=2025-01-27.acacia#create_account_token-account-company) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ownership_exemption_reason` | Added | [stripe.Account.Company](/api/accounts/update?api-version=2025-01-27.acacia#update_account-company), [stripe.Account.CreateParamsCompany](/api/accounts/create?api-version=2025-01-27.acacia#create_account-company), [stripe.Token.CreateParamsAccountCompany](/api/tokens/create_account?api-version=2025-01-27.acacia#create_account_token-account-company) |

#### PHP

This change doesn’t affect the PHP SDK.

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ownership_exemption_reason` | Added | [Account.company](/api/accounts/object?api-version=2025-01-27.acacia#account_object-company), [AccountCreateParams.company](/api/accounts/create?api-version=2025-01-27.acacia#create_account-company), [AccountUpdateParams.company](/api/accounts/update?api-version=2025-01-27.acacia#update_account-company), [TokenCreateParams.account.company](/api/tokens/create_account?api-version=2025-01-27.acacia#create_account_token-account-company) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ownership_exemption_reason` | Added | [Account.company](/api/accounts/object?api-version=2025-01-27.acacia#account_object-company), [AccountCreateParams.company](/api/accounts/create?api-version=2025-01-27.acacia#create_account-company), [AccountUpdateParams.company](/api/accounts/update?api-version=2025-01-27.acacia#update_account-company), [TokenCreateParams.account.company](/api/tokens/create_account?api-version=2025-01-27.acacia#create_account_token-account-company) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `OwnershipExemptionReason` | Added | [AccountCompanyParams](/api/accounts/create?api-version=2025-01-27.acacia#create_account-company), [AccountCompany](/api/accounts/object?api-version=2025-01-27.acacia#account_object-company), [TokenAccountCompanyParams](/api/tokens/create_account?api-version=2025-01-27.acacia#create_account_token-account-company) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `OwnershipExemptionReason` | Added | [AccountCompanyOptions](/api/accounts/create?api-version=2025-01-27.acacia#create_account-company), [AccountCompany](/api/accounts/object?api-version=2025-01-27.acacia#account_object-company), [TokenAccountCompanyOptions](/api/tokens/create_account?api-version=2025-01-27.acacia#create_account_token-account-company) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-01-27.acacia`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v13.4.0](https://github.com/stripe/stripe-ruby/releases/tag/v13.4.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v11.5.0](https://github.com/stripe/stripe-python/releases/tag/v11.5.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v16.5.0](https://github.com/stripe/stripe-php/releases/tag/v16.5.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v28.3.0](https://github.com/stripe/stripe-java/releases/tag/v28.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v17.6.0](https://github.com/stripe/stripe-node/releases/tag/v17.6.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v81.3.0](https://github.com/stripe/stripe-go/releases/tag/v81.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v47.3.0](https://github.com/stripe/stripe-dotnet/releases/tag/v47.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds directorship declaration to the Accounts API](https://docs.stripe.com/changelog/acacia/2025-01-27/directorship-declaration.md)
- [Adds proof of ultimate beneficial ownership as a document type](https://docs.stripe.com/changelog/acacia/2025-01-27/proof-of-ultimate-beneficial-ownership-document-support.md)
