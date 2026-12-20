<!-- Source URL: https://docs.stripe.com/changelog/acacia/2024-12-18/visa-compliance -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for responding to Visa compliance disputes

## What’s new

This change adds a [visa_compliance](https://docs.stripe.com/api/disputes/object.md?api-version=2024-12-18.acacia#dispute_object-evidence-enhanced_evidence-visa_compliance) object to the [Dispute](https://docs.stripe.com/api/disputes.md?api-version=2024-12-18.acacia) resource which allows you to [submit evidence](https://docs.stripe.com/api/disputes/update.md?api-version=2024-12-18.acacia#update_dispute-submit) for [Visa compliance disputes](https://docs.stripe.com/disputes/api/visa-compliance.md).

You can use [evidence.details.enhanced_eligibility.visa_compliance](https://docs.stripe.com/api/disputes/object.md?api-version=2024-12-18.acacia#dispute_object-evidence_details-enhanced_eligibility-visa_compliance) property to track whether the dispute qualifies for evidence submission.

## Impact

Businesses receive Visa compliance disputes when the card issuer believes the disputed transaction doesn’t conform to Visa’s network rules. If the parties can’t resolve Visa compliance disputes, the network resolves the dispute in exchange for a fee. (Visa refers to compliance cases filed by issuers pre-compliance disputes. Consult the [Visa rules](https://usa.visa.com/content/dam/VCOM/download/about-visa/visa-rules-public.pdf) to learn more about these disputes.)

If you contest a Visa compliance dispute, in addition to the applicable Stripe dispute fees, Stripe collects a 500 USD (or local equivalent) amount in order to cover the network costs associated with resolving Visa compliance disputes. Stripe refunds the  500 USD network fee if you win the dispute. To respond to Visa compliance disputes using the API, see our [API documentation](https://docs.stripe.com/disputes/api/visa-compliance.md).

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `visa_compliance` | Added | [Dispute#update.evidence.enhanced_evidence](/api/disputes/update?api-version=2024-12-18.acacia#update_dispute-evidence-enhanced_evidence), [Dispute.evidence.enhanced_evidence](/api/disputes/object?api-version=2024-12-18.acacia#dispute_object-evidence-enhanced_evidence), [Dispute.evidence_details.enhanced_eligibility](/api/disputes/object?api-version=2024-12-18.acacia#dispute_object-evidence_details-enhanced_eligibility) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `visa_compliance` | Added | [stripe.Dispute.Evidence.EnhancedEvidence](/api/disputes/object?api-version=2024-12-18.acacia#dispute_object-evidence-enhanced_evidence), [stripe.Dispute.EvidenceDetails.EnhancedEligibility](/api/disputes/object?api-version=2024-12-18.acacia#dispute_object-evidence_details-enhanced_eligibility), [stripe.Dispute.ModifyParamsEvidenceEnhancedEvidence](/api/disputes/update?api-version=2024-12-18.acacia#update_dispute-evidence-enhanced_evidence) |

#### PHP

This change doesn’t affect the PHP SDK.

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `visa_compliance` | Added | [Dispute.evidence.enhanced_evidence](/api/disputes/object?api-version=2024-12-18.acacia#dispute_object-evidence-enhanced_evidence), [Dispute.evidence_details.enhanced_eligibility](/api/disputes/object?api-version=2024-12-18.acacia#dispute_object-evidence_details-enhanced_eligibility), [DisputeUpdateParams.evidence.enhanced_evidence](/api/disputes/update?api-version=2024-12-18.acacia#update_dispute-evidence-enhanced_evidence) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `visa_compliance` | Added | [Dispute.evidence.enhanced_evidence](/api/disputes/object?api-version=2024-12-18.acacia#dispute_object-evidence-enhanced_evidence), [Dispute.evidence_details.enhanced_eligibility](/api/disputes/object?api-version=2024-12-18.acacia#dispute_object-evidence_details-enhanced_eligibility), [DisputeUpdateParams.evidence.enhanced_evidence](/api/disputes/update?api-version=2024-12-18.acacia#update_dispute-evidence-enhanced_evidence) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `VisaCompliance` | Added | [DisputeEvidenceDetailsEnhancedEligibility](/api/disputes/object?api-version=2024-12-18.acacia#dispute_object-evidence_details-enhanced_eligibility), [DisputeEvidenceEnhancedEvidenceParams](/api/disputes/object?api-version=2024-12-18.acacia#dispute_object-evidence-enhanced_evidence), [DisputeEvidenceEnhancedEvidence](/api/disputes/object?api-version=2024-12-18.acacia#dispute_object-evidence-enhanced_evidence) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `VisaCompliance` | Added | [DisputeEvidenceDetailsEnhancedEligibility](/api/disputes/object?api-version=2024-12-18.acacia#dispute_object-evidence_details-enhanced_eligibility), [DisputeEvidenceEnhancedEvidenceOptions](/api/disputes/object?api-version=2024-12-18.acacia#dispute_object-evidence-enhanced_evidence), [DisputeEvidenceEnhancedEvidence](/api/disputes/object?api-version=2024-12-18.acacia#dispute_object-evidence-enhanced_evidence) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2024-12-18.acacia`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v13.3.0](https://github.com/stripe/stripe-ruby/releases/tag/v13.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v11.4.0](https://github.com/stripe/stripe-python/releases/tag/v11.4.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v16.4.0](https://github.com/stripe/stripe-php/releases/tag/v16.4.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v28.2.0](https://github.com/stripe/stripe-java/releases/tag/v28.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v17.5.0](https://github.com/stripe/stripe-node/releases/tag/v17.5.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v81.2.0](https://github.com/stripe/stripe-go/releases/tag/v81.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v47.2.0](https://github.com/stripe/stripe-dotnet/releases/tag/v47.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
