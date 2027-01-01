<!-- Source URL: https://docs.stripe.com/api/v2/core/claimable-sandboxes/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Claimable Sandbox object

### The Claimable Sandbox object

```json
{
  "id": "clmsbx_test_61THl3VA5Zt5cTqbP16T9R4DRrSQbEWmWeLUx7WmOR8K",
  "object": "v2.core.claimable_sandbox",
  "channel": "public",
  "claimed_at": null,
  "created": "2025-01-01T00:00:00.000Z",
  "expires_at": "2025-03-01T00:00:00.000Z",
  "onboarding_link_details": {
    "url": "https://dashboard.stripe.com/onboard_sandbox/YWNjdF8xUnpQRldSb.....",
    "expires_at": "2025-01-07T01:00:00.000Z",
    "refresh_url": "https://example.com/refresh"
  },
  "owner_details": null,
  "prefill": {
    "country": "US",
    "email": "jenny.rosen@stripe.com",
    "name": "Jenny Sandbox"
  },
  "sandbox_details": {
    "account": "acct_1RzPFWRlMpFp5RCK",
    "api_keys": null
  },
  "status": "unclaimed",
  "livemode": false
}
```

## Attributes

- `id` (string)
  Unique identifier for the claimable sandbox.

- `object` (string, value is "v2.core.claimable_sandbox")
  String representing the object’s type. Objects of the same type share the same value of the object field.

- `channel` (enum)
  The distribution channel used to pre-install your Stripe App on the claimable sandbox. Use `testing` to install your app’s external test version or `public` to install its published version.
Possible enum values:
  - `public`
    Public channel.

  - `testing`
    Testing channel.

- `claimed_at` (timestamp, nullable)
  Time at which the sandbox was claimed. Set when the status is `claimed` or `live`. Represented as an RFC 3339 timestamp in UTC with millisecond precision, for example `2022-09-18T13:22:18.123Z`.

- `created` (timestamp)
  Time at which the sandbox was created. Represented as an RFC 3339 timestamp in UTC with millisecond precision, for example `2022-09-18T13:22:18.123Z`.

- `expires_at` (timestamp, nullable)
  Time at which the unclaimed sandbox expires. Null when the status is `claimed` or `live`. Represented as an RFC 3339 timestamp in UTC with millisecond precision, for example `2022-09-18T13:22:18.123Z`.

- `livemode` (boolean)
  Has the value `true` if the object exists in live mode or the value `false` if the object exists in test mode.

- [`onboarding_link_details`](https://docs.stripe.com/api/v2/core/claimable-sandboxes/object.md?query=onboarding_link_details) (object, nullable)
  Details about the onboarding link. Null when the sandbox status is `live` or `expired`.

- [`owner_details`](https://docs.stripe.com/api/v2/core/claimable-sandboxes/object.md?query=owner_details) (object, nullable)
  Details about the live mode owner account of the sandbox. This will be null until the sandbox is claimed.

- [`prefill`](https://docs.stripe.com/api/v2/core/claimable-sandboxes/object.md?query=prefill) (object)
  Values prefilled during the creation of the sandbox. When a user claims the sandbox, they will be able to update these values.

- [`sandbox_details`](https://docs.stripe.com/api/v2/core/claimable-sandboxes/object.md?query=sandbox_details) (object)
  Data about the Stripe sandbox object.

- `status` (enum)
  Status of the sandbox.
Possible enum values:
  - `claimed`
    Sandbox was claimed.

  - `expired`
    Sandbox is expired and can no longer be claimed.

  - `live`
    The live mode owner account of the sandbox has completed onboarding and is ready to go live. This is the terminal state and the claimable sandbox will no longer be updated in this status.

  - `unclaimed`
    Sandbox has not been claimed. Use the `claim_url` to claim the sandbox.
