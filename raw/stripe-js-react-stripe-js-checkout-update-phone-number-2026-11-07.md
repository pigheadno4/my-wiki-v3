<!-- Source URL: https://docs.stripe.com/js/react_stripe_js/checkout/update_phone_number -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Update the Customer's phone number

`updatePhoneNumber(phoneNumber: nullable string)`

Use this method to update the Customer's phone number. If your integration uses the [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md), the phone number is collected directly from the wallet and the value set by `updatePhoneNumber` is not used for express checkout payments.

- `phoneNumber`
  The Customer's phone number.

### Example

```title
Update the Customer's phone number
```
