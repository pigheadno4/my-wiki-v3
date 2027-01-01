<!-- Source URL: https://docs.stripe.com/api/tax/settings/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Tax Setting object

### The Tax Setting object

```json
{
  "object": "tax.settings",
  "defaults": {
    "tax_behavior": null,
    "tax_code": "txcd_10000000"
  },
  "head_office": {
    "address": {
      "city": null,
      "country": "US",
      "line1": null,
      "line2": null,
      "postal_code": null,
      "state": "CA"
    }
  },
  "livemode": false,
  "status": "active",
  "status_details": {
    "active": {}
  }
}
```

## Attributes

- `object` (string, value is "tax.settings")
  String representing the object’s type. Objects of the same type share the same value.

- [`defaults`](https://docs.stripe.com/api/tax/settings/object.md?query=defaults) (object)
  Default configuration to be used on Stripe Tax calculations.

- [`head_office`](https://docs.stripe.com/api/tax/settings/object.md?query=head_office) (object, nullable)
  The place where your business is located.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- `status` (enum)
  Whether these settings have the information Stripe Tax needs to calculate tax. It doesn’t reflect whether your integration is ready to collect tax.
Possible enum values:
  - `active`
    Tax `Settings` have the required information and ready for tax calculations.

  - `pending`
    A required setting is missing, such as the head office address, so tax calculations fail. This status requires intervention and doesn’t mean something is processing in the background. Check `status_details` for more information.

- [`status_details`](https://docs.stripe.com/api/tax/settings/object.md?query=status_details) (object)
  Information about the status.
