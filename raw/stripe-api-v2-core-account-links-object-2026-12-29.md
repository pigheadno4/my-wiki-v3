<!-- Source URL: https://docs.stripe.com/api/v2/core/account-links/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Account Link object

### The Account Link object

```json
{
  "object": "v2.core.account_link",
  "account": "acct_1Nv0FGQ9RKHgCVdK",
  "created": "2025-03-27T17:15:18.000Z",
  "expires_at": "2025-03-27T17:25:18.000Z",
  "url": "https://accounts.stripe.com/r/acct_1Nv0FGQ9RKHgCVdK#alu_test_61SGhyomRuz7xsw5216SGhyj0ASQdCLwMKdRUF3mi3H6",
  "use_case": {
    "account_onboarding": {
      "collection_options": {
        "fields": "currently_due",
        "future_requirements": "omit"
      },
      "refresh_url": "https://example.com/reauth",
      "return_url": "https://example.com/return"
    },
    "type": "account_onboarding"
  }
}
```

## Attributes

- `object` (string, value is "v2.core.account_link")
  String representing the object’s type. Objects of the same type share the same value of the object field.

- `account` (string)
  The ID of the connected account this Account Link applies to.

- `created` (timestamp)
  The timestamp at which this Account Link was created.

- `expires_at` (timestamp)
  The timestamp at which this Account Link will expire.

- `livemode` (boolean)
  Has the value `true` if the object exists in live mode or the value `false` if the object exists in test mode.

- `url` (string)
  The URL at which the account can access the Stripe-hosted flow.

- [`use_case`](https://docs.stripe.com/api/v2/core/account-links/object.md?query=use_case) (object)
  Describes the Stripe-hosted flow for this Account Link, including its type and flow-specific configuration.
