<!-- Source URL: https://docs.stripe.com/changelog/dahlia/2026-06-24/mastercard-compliance-disputes -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for Mastercard compliance disputes

## What’s new

Adds Mastercard compliance dispute support to the [Disputes API](https://docs.stripe.com/api/disputes.md?api-version=2026-06-24.dahlia). You can identify these disputes when `enhanced_eligibility_types` contains `mastercard_compliance`, or when `payment_method_details.case_type` is `compliance`, and the `reason` is `noncompliant`.

The `evidence_details.enhanced_eligibility.mastercard_compliance` object contains a `status` value of either `requires_fee_acknowledgement` or `fee_acknowledged`. To contest a Mastercard compliance dispute, include `evidence.enhanced_evidence.mastercard_compliance.fee_acknowledged` set to `true` when you submit evidence.

## Impact

If your integration automatically submits dispute evidence, check for `mastercard_compliance` in `enhanced_eligibility_types` before submitting evidence. For Mastercard compliance disputes, close the dispute without incurring the network fee or update your evidence submission flow to set  `evidence.enhanced_evidence.mastercard_compliance.fee_acknowledged` to `true`.

After you acknowledge the fee and submit evidence, `evidence_details.enhanced_eligibility.mastercard_compliance.status` changes to `fee_acknowledged`. We collect the Mastercard compliance network fee asynchronously and refund it if you win the dispute.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `mastercard_compliance` | Added | [Dispute#update.evidence.enhanced_evidence](/api/disputes/update?api-version=2026-06-24.dahlia#update_dispute-evidence-enhanced_evidence), [Dispute.evidence.enhanced_evidence](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-evidence-enhanced_evidence), [Dispute.evidence_details.enhanced_eligibility](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-evidence_details-enhanced_eligibility) |

| Value | Change | Enum |
| --- | --- | --- |
| `mastercard_compliance` | Added | [Dispute.enhanced_eligibility_types](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-enhanced_eligibility_types) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `mastercard_compliance` | Added | [Dispute::Evidence::EnhancedEvidence](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-evidence-enhanced_evidence), [DisputeUpdateParams::Evidence::EnhancedEvidence](/api/disputes/update?api-version=2026-06-24.dahlia#update_dispute-evidence-enhanced_evidence), [Dispute::EvidenceDetail::EnhancedEligibility](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-evidence_details-enhanced_eligibility) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `mastercard_compliance` | Added | [Dispute.Evidence.EnhancedEvidence](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-evidence-enhanced_evidence), [DisputeModifyParamsEvidenceEnhancedEvidence](/api/disputes/update?api-version=2026-06-24.dahlia#update_dispute-evidence-enhanced_evidence), [Dispute.EvidenceDetail.EnhancedEligibility](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-evidence_details-enhanced_eligibility) |

| Value | Change | Enum |
| --- | --- | --- |
| `mastercard_compliance` | Added | [Dispute.enhanced_eligibility_types](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-enhanced_eligibility_types) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `mastercard_compliance` | Added | [Dispute.evidence.enhanced_evidence](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-evidence-enhanced_evidence), [Dispute.update().$params.evidence.enhanced_evidence](/api/disputes/update?api-version=2026-06-24.dahlia#update_dispute-evidence-enhanced_evidence), [Dispute.evidence_details.enhanced_eligibility](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-evidence_details-enhanced_eligibility) |

| Value | Change | Enum |
| --- | --- | --- |
| `mastercard_compliance` | Added | [Dispute.enhanced_eligibility_types](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-enhanced_eligibility_types) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `mastercardCompliance` | Added | [Dispute.evidence.enhanced_evidence](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-evidence-enhanced_evidence), [DisputeUpdateParams.evidence.enhanced_evidence](/api/disputes/update?api-version=2026-06-24.dahlia#update_dispute-evidence-enhanced_evidence), [Dispute.evidence_details.enhanced_eligibility](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-evidence_details-enhanced_eligibility) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `mastercard_compliance` | Added | [Dispute.evidence.enhanced_evidence](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-evidence-enhanced_evidence), [DisputeUpdateParams.evidence.enhanced_evidence](/api/disputes/update?api-version=2026-06-24.dahlia#update_dispute-evidence-enhanced_evidence), [Dispute.evidence_details.enhanced_eligibility](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-evidence_details-enhanced_eligibility) |

| Value | Change | Enum |
| --- | --- | --- |
| `mastercard_compliance` | Added | [Dispute.enhanced_eligibility_types](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-enhanced_eligibility_types) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `MastercardCompliance` | Added | [DisputeEvidenceEnhancedEvidence](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-evidence-enhanced_evidence), [DisputeEvidenceEnhancedEvidenceParams](/api/disputes/update?api-version=2026-06-24.dahlia#update_dispute-evidence-enhanced_evidence), [DisputeEvidenceDetailsEnhancedEligibility](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-evidence_details-enhanced_eligibility) |

| Value | Change | Enum |
| --- | --- | --- |
| `mastercard_compliance` | Added | [Dispute.EnhancedEligibilityTypes](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-EnhancedEligibilityTypes) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `MastercardCompliance` | Added | [Dispute.Evidence.EnhancedEvidence](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-evidence-enhanced_evidence), [DisputeEvidenceEnhancedEvidenceOptions](/api/disputes/update?api-version=2026-06-24.dahlia#update_dispute-evidence-enhanced_evidence), [Dispute.EvidenceDetails.EnhancedEligibility](/api/disputes/object?api-version=2026-06-24.dahlia#dispute_object-evidence_details-enhanced_eligibility) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-06-24.dahlia`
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

- [Adds buyer ID support for Bizum payments](https://docs.stripe.com/changelog/dahlia/2026-06-24/bizum-payments-buyer-id.md)
- [Enables manual capture for Sunbit payments](https://docs.stripe.com/changelog/dahlia/2026-06-24/enables-manual-capture-for-sunbit-payments.md)
- [Adds buyer ID support for BLIK payments](https://docs.stripe.com/changelog/dahlia/2026-06-24/blik-payments-buyer-id.md)
- [Adds a fingerprint to Pix payment method details](https://docs.stripe.com/changelog/dahlia/2026-06-24/pix-fingerprint-payment-method-details.md)
- [Adds transaction link ID to card payment method details for Mastercard and Maestro transactions](https://docs.stripe.com/changelog/dahlia/2026-06-24/card-payment-method-details-transaction-link-id.md)
- [Adds payment method options for Sunbit in Checkout Sessions](https://docs.stripe.com/changelog/dahlia/2026-06-24/sunbit-checkout-pmo.md)
- [Adds support for the Sui network and USDsui token for crypto payments](https://docs.stripe.com/changelog/dahlia/2026-06-24/sui-network-and-usdsui-token-support.md)
- [Adds support for recurring payments with Satispay](https://docs.stripe.com/changelog/dahlia/2026-06-24/satispay-recurring-payments.md)
