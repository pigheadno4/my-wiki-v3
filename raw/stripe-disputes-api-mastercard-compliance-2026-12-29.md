<!-- Source URL: https://docs.stripe.com/disputes/api/mastercard-compliance -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Mastercard compliance disputes

Use the API to respond to Mastercard compliance disputes.

Businesses receive Mastercard compliance disputes in certain cases when the card issuer believes the disputed transaction doesn’t conform to Mastercard’s network rules. If Mastercard compliance disputes can’t be resolved between the parties, the dispute is resolved by the network in exchange for a fee.

If you contest a Mastercard compliance dispute, in addition to the applicable Stripe dispute fees, Stripe collects a 500 USD (or local equivalent) amount to cover the network costs associated with resolving Mastercard compliance disputes. Stripe refunds the 500 USD if you win the dispute.

> Compliance cases filed by issuers are referred to as pre-compliance disputes by Mastercard. Mastercard uses a two-stage escalation process where a pre-compliance filing can escalate to a full compliance case.

## Identify Mastercard compliance disputes 

You can identify a Mastercard compliance dispute from the [Dispute object](https://docs.stripe.com/api/disputes/object.md).

Use any of the following indicators to identify a Mastercard compliance dispute:

- [payment_method_details.card.case_type](https://docs.stripe.com/api/disputes/object.md#dispute_object-payment_method_details-card-case_type) is set to `compliance`.
- [enhanced_eligibility_types](https://docs.stripe.com/api/disputes/object.md#dispute_object-enhanced_eligibility_types) contains `mastercard_compliance`.
- [reason](https://docs.stripe.com/api/disputes/object.md#dispute_object-reason) is `noncompliant`.

```json
{
  "id": "du_TFCU9xJ2Gsj7BAiAoQok8Icp",
  "charge": "ch_vEUUPELhHVkPbMN1md3B0vG7",
  "enhanced_eligibility_types": ["mastercard_compliance"],
  "reason": "noncompliant",
  "payment_method_details": {
    "card": {
      "brand": "mastercard",
      "case_type": "compliance"
    }
  }
}
```

## Close Mastercard compliance disputes using the API

Closing a Mastercard compliance dispute indicates that you don’t have any evidence to submit and are essentially dismissing the dispute, acknowledging it as lost. You aren’t charged the 500 USD Mastercard compliance network fee if you choose to close the dispute.

To close a dispute, use [Close a dispute](https://docs.stripe.com/api/disputes/close.md).

> Closing a dispute is irreversible.

## Respond to Mastercard compliance disputes using the API

The process of responding to a Mastercard compliance dispute is similar to responding to other disputes. You can use [Update a dispute](https://docs.stripe.com/api/disputes/update.md) to submit evidence to counter a dispute.

For Mastercard compliance disputes, you must explicitly acknowledge a 500 USD network fee using [enhanced evidence](https://docs.stripe.com/api/disputes/object.md#dispute_object-evidence-enhanced_evidence). Stripe withdraws the 500 USD network fee from your balance asynchronously after you submit evidence, typically within 1-2 days. Stripe refunds this network fee if you win the dispute.

To acknowledge the network fee, you must set [evidence.enhanced_evidence.mastercard_compliance.fee_acknowledged](https://docs.stripe.com/api/disputes/object.md#dispute_object-evidence-enhanced_evidence-mastercard_compliance-fee_acknowledged) to `true` when submitting evidence.

```json
{
  "id": "du_TFCU9xJ2Gsj7BAiAoQok8Icp",
  "charge": "ch_vEUUPELhHVkPbMN1md3B0vG7",
  "evidence": {
    ...
    "enhanced_evidence": {
      "mastercard_compliance": {
        "fee_acknowledged": true
      }
    }
  }
  ...
}
```

If you acknowledge the Mastercard compliance network fee, [evidence_details.enhanced_eligibility.mastercard_compliance.status](https://docs.stripe.com/api/disputes/object.md#dispute_object-evidence_details-enhanced_eligibility-mastercard_compliance-status) changes to `fee_acknowledged`, indicating your acknowledgement.

```json
{
  "id": "du_TFCU9xJ2Gsj7BAiAoQok8Icp",
  "charge": "ch_vEUUPELhHVkPbMN1md3B0vG7",
  "evidence": {
    ...
    "enhanced_evidence": {
      "mastercard_compliance": {
        "fee_acknowledged": true
      }
    }
  },
  "evidence_details": {
    ...
    "enhanced_eligibility": {
      "mastercard_compliance": {
        "status": "fee_acknowledged"
      }
    }
  }
  ...
}
```

> If you attempt to submit evidence for a Mastercard compliance dispute without acknowledging the network fee, Stripe returns an error response and doesn’t submit your provided evidence.

## Testing 

To test responding to Mastercard compliance disputes, use the following test card, which creates a Mastercard compliance dispute:

| Testing Method | Token |
| --- | --- |
| Card Number | 5105008400000002 |
| PaymentMethod | `pm_card_createMastercardComplianceDispute` |
| Token | `tok_createMastercardComplianceDispute` |

Similar to live mode Mastercard compliance disputes, Stripe returns an error response if you submit evidence without acknowledging the network fee.

> To simulate a `won` or `lost` state for the overall dispute, set [uncategorized_text](https://docs.stripe.com/api/disputes/update.md#update_dispute-evidence-uncategorized_text) to `winning_evidence` or `losing_evidence` as outlined in [Testing](https://docs.stripe.com/testing.md?testing-method=card-numbers#evidence).
