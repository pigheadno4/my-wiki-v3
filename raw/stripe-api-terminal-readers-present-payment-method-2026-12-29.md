<!-- Source URL: https://docs.stripe.com/api/terminal/readers/present_payment_method -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Simulate presenting a payment method

Presents a payment method on a simulated reader. Can be used to simulate accepting a payment, saving a card or refunding a transaction.

## Request

```curl
curl -X POST https://api.stripe.com/v1/test_helpers/terminal/readers/tmr_gLeqlF03xvlBympS9RfZqdpF/present_payment_method \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "tmr_gLeqlF03xvlBympS9RfZqdpF",
  "object": "terminal.reader",
  "action": {
    "failure_code": null,
    "failure_message": null,
    "process_payment_intent": {
      "payment_intent": "pi_1Gt0582eZvKYlo2CGSidzWqK"
    },
    "status": "succeeded",
    "type": "process_payment_intent"
  },
  "device_sw_version": null,
  "device_type": "bbpos_wisepos_e",
  "ip_address": "192.168.2.2",
  "label": "Blue Rabbit",
  "last_seen_at": null,
  "livemode": false,
  "location": null,
  "metadata": {},
  "serial_number": "123-456-789",
  "status": "online"
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

- `amount_tip` (integer, optional)
  Simulated on-reader tip amount.

- [`card`](https://docs.stripe.com/api/terminal/readers/present_payment_method.md?query=card) (object, optional)
  Simulated data for the card payment method.

- [`card_present`](https://docs.stripe.com/api/terminal/readers/present_payment_method.md?query=card_present) (object, optional)
  Simulated data for the card_present payment method.

- [`interac_present`](https://docs.stripe.com/api/terminal/readers/present_payment_method.md?query=interac_present) (object, optional)
  Simulated data for the interac_present payment method.

- `type` (enum, optional)
  Simulated payment type.
Possible enum values:
  - `card`
    Simulate a `card` payment method

  - `card_present`
    Simulate a `card_present` payment method

  - `interac_present`
    Simulate a `interac_present` payment method

## Returns

Returns an updated `Reader` resource.
