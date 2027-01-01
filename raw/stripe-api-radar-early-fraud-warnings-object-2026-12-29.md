<!-- Source URL: https://docs.stripe.com/api/radar/early_fraud_warnings/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Early Fraud Warning object

### The Early Fraud Warning object

```json
{
  "id": "issfr_1NnrwHBw2dPENLoi9lnhV3RQ",
  "object": "radar.early_fraud_warning",
  "actionable": true,
  "charge": "ch_1234",
  "created": 123456789,
  "fraud_type": "misc",
  "livemode": false
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "radar.early_fraud_warning")
  String representing the object’s type. Objects of the same type share the same value.

- `actionable` (boolean)
  An EFW is actionable if it has not received a dispute and has not been fully refunded. You may wish to proactively refund a charge that receives an EFW, in order to avoid receiving a dispute later.

- `charge` (string, expandable (can be expanded into an object with the `expand` request parameter))
  ID of the charge this early fraud warning is for, optionally expanded.

- `created` (timestamp)
  Time at which the object was created. Measured in seconds since the Unix epoch.

- `fraud_type` (string)
  The type of fraud labelled by the issuer. One of `card_never_received`, `fraudulent_card_application`, `made_with_counterfeit_card`, `made_with_lost_card`, `made_with_stolen_card`, `misc`, `unauthorized_use_of_card`.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- `payment_intent` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  ID of the Payment Intent this early fraud warning is for, optionally expanded.
