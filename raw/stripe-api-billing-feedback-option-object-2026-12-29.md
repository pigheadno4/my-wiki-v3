<!-- Source URL: https://docs.stripe.com/api/billing/feedback-option/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Feedback Option object

### The Feedback Option object

```json
{
  "id": "fo_1MowQVLkdIwHu7ixeRlqHVzs",
  "object": "billing.feedback_option",
  "description": "Too expensive",
  "livemode": false,
  "status": "active",
  "status_transitions": {
    "deactivated_at": null
  }
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "billing.feedback_option")
  String representing the object’s type. Objects of the same type share the same value.

- `description` (string)
  An arbitrary string attached to the object. Often useful for displaying to users.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- `status` (enum)
  The feedback option’s status.
Possible enum values:
  - `active`
    The feedback option is active and available for use.

  - `inactive`
    The feedback option has been deactivated and is no longer available for use.

- [`status_transitions`](https://docs.stripe.com/api/billing/feedback-option/object.md?query=status_transitions) (object)
  Set of key-value pairs indicating when the feedback option transitioned to a given status.
