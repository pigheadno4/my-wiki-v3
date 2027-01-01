<!-- Source URL: https://docs.stripe.com/api/financial_connections/ownership/object -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Account Ownership object

### The Account Ownership object

```json
{
  "id": "fcaowns_1MwVKR2eZvKYlo2CGV7Mmt6s",
  "object": "financial_connections.account_ownership",
  "created": 1681412227,
  "owners": {
    "object": "list",
    "data": [],
    "has_more": false,
    "url": "/v1/financial_connections/accounts/fca_1MwVKR2eZvKYlo2CoMV2L3PV/owners?ownership=fcaowns_1MwVKR2eZvKYlo2CGV7Mmt6s"
  }
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "financial_connections.account_ownership")
  String representing the object’s type. Objects of the same type share the same value.

- `created` (timestamp)
  Time at which the object was created. Measured in seconds since the Unix epoch.

- [`owners`](https://docs.stripe.com/api/financial_connections/ownership/object.md?query=owners) (object)
  A paginated list of owners for this account.
