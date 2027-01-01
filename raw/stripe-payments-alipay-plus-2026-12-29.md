<!-- Source URL: https://docs.stripe.com/payments/alipay-plus -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Alipay+ payments

Accept in-person payments from participating Alipay+ wallets with Stripe Terminal.

Alipay+ is a network of digital wallets that lets customers pay in person by scanning a single Alipay+ QR code displayed by a Terminal reader or your POS app.

Participating providers include:

- Alipay
- AlipayHK
- Bigpay
- BillEase
- Bluecode
- Boost
- BPI
- DANA
- GCash
- GrabPay
- Hipay
- iFAST Global Bank
- K PLUS
- Kakao Pay
- Kredivo
- Maya
- MPay
- MyBank
- NAVER Pay
- OCBC Digital
- PayPay
- ShopeePay
- Starryblu
- Tinaba
- Toss
- Touch 'n Go eWallet
- TrueMoney
- Wise

See the [Alipay+ mobile payment provider list](https://www.alipayplus.com/mobile-payment-provider-list/) for information about participating providers. Availability through Stripe depends on the business location and payment currency.

### Request access to Alipay+ on Terminal

Alipay+ is available in private preview for in-person payments on Stripe Terminal only. Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/alipay-plus" \
  -d '{"email": "EMAIL", "preview": "terminal_alipay_plus_preview"}'
```

Alipay+ uses the `alipay_plus` payment method type. It’s separate from [Alipay](https://docs.stripe.com/payments/alipay.md), which uses `alipay` for online payments. Enabling either payment method doesn’t enable the other.

You accept the supported Alipay+ wallet bundle as a whole. You can’t enable, disable, or select individual wallets within the bundle.
Payment method family: Wallets
Single-use or reusable: Single-use
Payment method activation: Approval required
Payment confirmation timing: Immediate
Settlement timing: Standard payout schedule
## Eligibility and availability 

Your business must have access to the private preview, operate in a supported [Terminal region](https://docs.stripe.com/terminal/payments/regional.md), and complete account and location onboarding for Alipay+.

### Business locations

Alipay+ is available to eligible businesses in the following countries and regions, subject to Terminal availability and supported country and currency combinations.

AMER: US

EMEA: AT, BE, BG, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GI, HR, HU, IE, IT, LI, LT, LU, LV, MT, NL, NO, PT, RO, SE, SI, SK

APAC: AU, HK, MY, NZ, SG

### Payment support

| Property | Support |
| --- | --- |
| Customer locations | Cross-border payments from visiting customers. Only AlipayHK in Hong Kong supports domestic payments. |
| Presentment currencies | AUD, CNY, EUR, GBP, HKD, MYR, NZD, SGD, USD. Available currencies depend on your business location. |
| Minimum transaction amount | 0.50 USD or the equivalent in the payment currency. |
| Payment method reuse | Single-use. You can’t create standalone Alipay+ payment methods or attach them to a customer. |

## Capabilities 

Alipay+ supports one-time payments with automatic capture and full or partial refunds.
Recurring payments: ✗ Not supported

Payment authorizations:
  ✗ Extended authorizations
  ✗ Flexible extended authorizations
  ✗ Incremental authorizations
  ✗ Decremental authorizations
  ✗ Reauthorizations

Payment captures:
  ✗ Manual capture
  ✗ Partial capture
  ✗ Multicapture
  ✗ Overcapture

Refunds:
  ✓ Full refunds
  ✓ Partial refunds
  Submission window: 90 days
  Processing time: 5 minutes

Disputes:
  ✗ Full disputes
  ✗ Partial disputes
### Refunds 

Submit full or partial refunds within 90 days of the original payment using the [Dashboard](https://dashboard.stripe.com/payments) or the [Refunds API](https://docs.stripe.com/api/refunds/create.md). Refunds are asynchronous and take up to 5 minutes to complete. You can’t cancel an Alipay+ refund or refund more than the original payment amount.

### Disputes 

Alipay+ doesn’t support the standard dispute process. If a customer needs their money returned, you can issue a full or partial refund.

## Stripe product support 

Alipay+ is only available for payments processed through Terminal. It isn’t an online payment method, even though it uses the Payment Intents API.

| Product or API | Support |
| --- | --- |
| Terminal | Supported in private preview. |
| Payment Intents API | Supported for Terminal payments only. |
| Connect | Supported. |
| Checkout, Payment Links, and Payment Element | Not supported. |
| Billing, Invoicing, and subscriptions | Not supported. |
| Setup Intents API, mandates, and saving payment methods | Not supported. Don’t set `setup_future_usage` on the PaymentIntent. |
| Dynamic payment methods and automatic payment methods | Not supported. Specify `alipay_plus` in `payment_method_types`. |
| Offline payments | Not supported. You need a network connection. |

## Customer experience 

The customer completes the payment in their participating wallet app, without a browser redirect.

1. Your Terminal integration starts an Alipay+ payment.
2. The reader or your POS app displays a dynamic Alipay+ QR code for that payment, depending on the reader type.
3. The customer scans the code with a participating wallet app and authorizes the payment.
4. Terminal confirms the payment result.

The Alipay+ QR code expires after 3 minutes. The customer must complete payment before it expires, whether the reader or your POS app displays the code.
