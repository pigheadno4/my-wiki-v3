<!-- Source URL: https://docs.stripe.com/api/terminal/hardware_products/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The TerminalHardwareProduct object

### The TerminalHardwareProduct object

```json
{
  "id": "thpr_MJfotcxYT5Hwsm",
  "object": "terminal.hardware_product",
  "status": "available",
  "type": "bbpos_wisepos_e",
  "unavailable_after": null
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "terminal.hardware_product")
  String representing the object’s type. Objects of the same type share the same value.

- `status` (enum)
  The status of the terminal hardware product.
Possible enum values:
  - `available`
    Available for new orders.

  - `unavailable`
    Can no longer be used for order creation.

- `type` (enum)
  The type of product.
Possible enum values:
  - `bbpos_chipper2x`
    BBPOS Chipper™ 2X BT

  - `bbpos_wisepad3`
    BBPOS WisePad™ 3

  - `bbpos_wisepos_e`
    BBPOS WisePOS™ E

  - `bbpos_wisepos_e_devkit`
    BBPOS WisePOS™ E Devkit

  - `stripe_m2`
    Stripe Reader M2

  - `stripe_s700`
    Stripe Reader S700

  - `stripe_s700_devkit`
    Stripe Reader S700 Devkit

  - `stripe_s710`
    Stripe Reader S710

  - `stripe_s710_devkit`
    Stripe Reader S710 Devkit

  - `stripe_t600`
    Stripe Reader T600

  - `stripe_t600_devkit`
    Stripe Reader T600 Devkit

  - `stripe_u200`
    Stripe Reader U200

  - `verifone_m425`
    Verifone M425

  - `verifone_p400`
  - `verifone_p630`
    Verifone P630

  - `verifone_ux700`
    Verifone UX700

  - `verifone_ux700_devkit`
    Verifone UX700 Devkit

  - `verifone_v660p`
    Verifone V660p

  - `verifone_v660p_devkit`
    Verifone V660p Devkit

- `unavailable_after` (integer, nullable)
  If all the SKUs for this product have an unavailable_after then this is the max unavailable_after in UNIX timestamp. Otherwise, null.
