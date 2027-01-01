<!-- Source URL: https://docs.stripe.com/payments/unionpay -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# UnionPay

Accept UnionPay cards, including when customers pay with Apple Pay.

Accept UnionPay cards with your existing [card payment integration](https://docs.stripe.com/payments/accept-a-payment.md). Check [online card brand capabilities](https://docs.stripe.com/payments/cards.md#online-card-brand-capabilities) for supported business locations. See [payment method integration options](https://docs.stripe.com/payments/payment-methods/integration-options.md) for supported integrations.

## Apple Pay support 

Eligible businesses can accept UnionPay through Apple Pay on the web and in iOS apps. On the web, customers can pay in compatible mobile browsers or desktop Safari. Use UnionPay only for [supported payment flows](https://docs.stripe.com/payments/unionpay.md#limitations).

### Business locations 

Stripe accounts in the following countries and regions can accept UnionPay through Apple Pay:

- AT
- AU
- BE
- BG
- CH
- CY
- CZ
- DE
- DK
- EE
- ES
- FI
- FR
- GB
- GI
- GR
- HK
- HR
- HU
- IE
- IT
- LI
- LT
- LU
- LV
- MT
- MY
- NL
- NO
- NZ
- PL
- PT
- RO
- SE
- SG
- SI
- SK

### Limitations 

These limitations apply to every UnionPay through Apple Pay integration. The following aren’t supported:

- Card validations or setup-only flows, such as collecting a payment method through a `SetupIntent`.
- Payments with a zero total, including free trial setups.
- Saving a payment method for future off-session payments.
- Recurring payments, off-session payments, and other merchant-initiated transactions (MITs), including subscription renewals, unscheduled charges, and automatic reloads.

## Integrate on the web 

Follow the [Apple Pay web integration guide](https://docs.stripe.com/apple-pay.md?platform=web) for prerequisites and domain registration.

Stripe automatically enables UnionPay through Apple Pay for eligible merchants using:

- [Checkout](https://docs.stripe.com/payments/checkout.md)
- [Payment Links](https://docs.stripe.com/payment-links.md)
- Supported [Elements](https://docs.stripe.com/payments/elements.md)
- Existing [Payment Request Button](https://docs.stripe.com/stripe-js/elements/payment-request-button.md) integrations (deprecated)

This also applies to a custom checkout UI that uses a Stripe-managed wallet request.

### Advanced: custom web requests 

If you create your own Apple Pay request on the web:

- Include `chinaUnionPay` in `supportedNetworks`.
- After all request changes, add `supportsEMV` to `merchantCapabilities` only if `supportedNetworks` includes `chinaUnionPay`. Otherwise, leave out `supportsEMV`.

> #### Enable EMV only with UnionPay
> 
> Only include `supportsEMV` when the final `supportedNetworks` list includes `chinaUnionPay`. Enabling EMV without UnionPay might cause Mastercard payments to fail.

## Integrate on iOS 

Follow the [Apple Pay iOS integration guide](https://docs.stripe.com/apple-pay.md?platform=ios) to set up Apple Pay in your app.

To set up UnionPay:

- Add the UnionPay network.
- Set the EMV capability.

On the final payment request, enable both UnionPay and EMV or disable both.

When your app starts, configure the SDK with UnionPay as an enabled Apple Pay network. Import `StripeCore` in the file where you configure the SDK.

#### Swift

```swift
StripeAPI.additionalEnabledApplePayNetworks = [.chinaUnionPay]
```

Keep any other additional networks your app uses in the same array.

> #### Enable EMV only with UnionPay
> 
> Only include `.emv` when the final `supportedNetworks` list includes `.chinaUnionPay`. Enabling EMV without UnionPay might cause Mastercard payments to fail. This applies to both iOS integrations.

Follow the steps for each integration you use. If your app uses both PaymentSheet and a standalone Apple Pay button, complete both tabs.

#### Stripe prebuilt UI (PaymentSheet)

### Configure PaymentSheet 

Add the EMV check to the Apple Pay configuration from the [prebuilt UI guide](https://docs.stripe.com/payments/mobile/accept-payment.md?platform=ios&type=payment#apple-pay). Replace the placeholders with your own values in quotes:

- `merchantId`: Your registered Apple Pay merchant ID, such as `"merchant.com.example"`.
- `merchantCountryCode`: Your Stripe account’s two-letter country code, such as `"SG"` for Singapore. Choose a [supported business location](https://docs.stripe.com/payments/unionpay.md#business-eligibility).

If you already have handlers, keep them and run the EMV check after your other request changes.

```swift
var configuration = PaymentSheet.Configuration()
configuration.applePay = .init(
    merchantId: <#YOUR_APPLE_PAY_MERCHANT_ID#>,
    merchantCountryCode: <#YOUR_STRIPE_ACCOUNT_COUNTRY_CODE#>,
    customHandlers: .init(
        paymentRequestHandler: { paymentRequest in
            if paymentRequest.supportedNetworks.contains(.chinaUnionPay) {
                paymentRequest.merchantCapabilities.insert(.emv)
            } else {
                paymentRequest.merchantCapabilities.remove(.emv)
            }
            return paymentRequest
        }
    )
)
```

Use this configuration to create PaymentSheet or its flow controller.

#### Apple Pay button

### Configure the payment request 

Update `handleApplePayButtonTapped` in the guide’s [Create the payment request](https://docs.stripe.com/apple-pay.md?platform=ios#create-payment-request) step.

After all request changes, set `.emv` to match the final networks before creating `STPApplePayContext`:

```swift
if paymentRequest.supportedNetworks.contains(.chinaUnionPay) {
    paymentRequest.merchantCapabilities.insert(.emv)
} else {
    paymentRequest.merchantCapabilities.remove(.emv)
}
```

If you create your own `PKPaymentRequest` for a supported one-time payment, add `.chinaUnionPay` to `supportedNetworks`. If you use your own PassKit controller, make these changes before presenting it.

To test UnionPay on a device, add a real UnionPay card to Wallet and use your test API keys.

## Sandbox testing 

Follow the Apple Pay testing guide for [web](https://docs.stripe.com/apple-pay.md?platform=web#test-apple-pay) or [iOS](https://docs.stripe.com/apple-pay.md?platform=ios#test-apple-pay) to test in a sandbox without making live payments.
