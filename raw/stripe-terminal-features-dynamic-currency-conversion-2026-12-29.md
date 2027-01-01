<!-- Source URL: https://docs.stripe.com/terminal/features/dynamic-currency-conversion -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Dynamic Currency Conversion

Let your customers pay in their local currencies.

> #### Stripe approval required
> 
> Dynamic Currency Conversion (DCC) is in private preview. You must request access and receive Stripe approval before using DCC, including in testing. Having DCC methods available in your SDK doesn’t mean Stripe has enabled your account.

**Available for**:

- [Smart readers](https://docs.stripe.com/terminal/smart-readers.md), [Tap to Pay on Android](https://docs.stripe.com/terminal/payments/setup-reader/tap-to-pay.md?platform=android)
- Select [countries](https://docs.stripe.com/terminal/features/dynamic-currency-conversion.md#supported-countries)

Allowing customers to pay in their local currencies can help increase conversion and revenue. Using Stripe Terminal, you can offer Dynamic Currency Conversion (DCC) to let your customers:

- See the price in their own local currency.
- Compare it to the price in the transaction’s original currency.
- Evaluate the foreign exchange rate and associated fees.
- Make a fully informed currency selection.

Stripe Terminal’s pre-certified UIs help you comply with regulatory and card network rules applicable to DCC transactions, including:

- You must offer cardholders an informed choice to accept or decline DCC.
- Cardholders must actively choose the DCC offer prior to transaction processing.

Dynamic Currency Conversion is available on Visa and Mastercard transactions only. Visa and Mastercard reserve the right to withdraw a business’s eligibility for the DCC program—for example, in the event of elevated disputes, or non-compliant behavior such as verbal steering.

Dynamic Currency Conversion isn’t compatible with on-receipt tipping or [surcharging](https://docs.stripe.com/terminal/features/surcharges.md).

While our pre-certified UIs help you comply with applicable requirements, you’re responsible for your compliance with all applicable laws, regulations, and network rules if you offer DCC to your customers.

### Request access to Dynamic Currency Conversion

Request access through the Terminal beta signup form. Submitting a request doesn't enable DCC.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/terminal/features/dynamic-currency-conversion" \
  -d '{"email": "EMAIL", "preview": "stripe_terminal_betas_preview"}'
```

## Country availability 

- AT
- AU
- BE
- CA
- CH
- CZ
- DE
- DK
- ES
- FI
- FR
- GB
- IE
- IT
- LU
- MY
- NL
- NO
- NZ
- PL
- PT
- SE
- SG
- US
