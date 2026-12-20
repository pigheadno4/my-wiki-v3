<!-- Source URL: https://docs.stripe.com/api/terminal/connection_tokens/object -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Connection Token object

### The Connection Token object

```json
{
  "object": "terminal.connection_token",
  "secret": "pst_test_YWNjdF8xTTJKVGtMa2RJd0h1N2l4LE81ZEdIalZ6NlVuMUdjM3c3WkRnN0ZYRHZxRURwTXo_00gNK2DWAV"
}
```

## Attributes

- `object` (string, value is "terminal.connection_token")
  String representing the object’s type. Objects of the same type share the same value.

- `location` (string, nullable)
  The id of the location that this connection token is scoped to. Note that location scoping only applies to internet-connected readers. For more details, see [the docs on scoping connection tokens](https://docs.stripe.com/terminal/fleet/locations-and-zones.md?dashboard-or-api=api#connection-tokens).

- `secret` (string)
  Your application should pass this token to the Stripe Terminal SDK.
