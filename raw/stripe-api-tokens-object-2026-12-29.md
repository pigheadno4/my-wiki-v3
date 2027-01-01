<!-- Source URL: https://docs.stripe.com/api/tokens/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Token object

### The Token object

```json
{
  "id": "tok_1N3T00LkdIwHu7ixt44h1F8k",
  "object": "token",
  "card": {
    "id": "card_1N3T00LkdIwHu7ixRdxpVI1Q",
    "object": "card",
    "address_city": null,
    "address_country": null,
    "address_line1": null,
    "address_line1_check": null,
    "address_line2": null,
    "address_state": null,
    "address_zip": null,
    "address_zip_check": null,
    "brand": "Visa",
    "country": "US",
    "cvc_check": "unchecked",
    "dynamic_last4": null,
    "exp_month": 5,
    "exp_year": 2026,
    "fingerprint": "mToisGZ01V71BCos",
    "funding": "credit",
    "last4": "4242",
    "metadata": {},
    "name": null,
    "tokenization_method": null,
    "wallet": null
  },
  "client_ip": "52.35.78.6",
  "created": 1683071568,
  "livemode": false,
  "type": "card",
  "used": false
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "token")
  String representing the object’s type. Objects of the same type share the same value.

- [`bank_account`](https://docs.stripe.com/api/tokens/object.md?query=bank_account) (object, nullable)
  Hash describing the bank account.

- [`card`](https://docs.stripe.com/api/tokens/object.md?query=card) (object, nullable)
  Hash describing the card used to make the charge.

- `client_ip` (string, nullable)
  IP address of the client that generates the token.

- `created` (timestamp)
  Time at which the object was created. Measured in seconds since the Unix epoch.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- `type` (string)
  Type of the token: `account`, `bank_account`, `card`, or `pii`.

- `used` (boolean)
  Determines if you have already used this token (you can only use tokens once).
