<!-- Source URL: https://docs.stripe.com/js/react_stripe_js/checkout/update_phone_number -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Update the Customer's phone number

`updatePhoneNumber(phoneNumber: nullable string)`

Updates the customer's phone number. Requires `phone_number_collection.enabled` to be `true` on the Checkout Session.

If your integration uses the [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md), the phone number is collected directly from the wallet and the value set by `updatePhoneNumber` isn't used for express checkout payments.

Use this method when you collect a phone number outside an Address Element. If you set a phone number with this method and an Address Element is mounted and collecting a phone number when you call [confirm](https://docs.stripe.com/js/custom_checkout/confirm.md), confirmation fails because both sources provide a phone number. Pass `null` to clear a previously set phone number before using the Address Element's value.

- `phoneNumber`
  The Customer's phone number.

### Example

```title
Update the Customer's phone number
```
