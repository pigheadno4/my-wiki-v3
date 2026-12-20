<!-- Source URL: https://docs.stripe.com/payments/3d-secure/japan-exemptions -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Japan 3DS mandate exemptions

Use exemptions to reduce cardholder friction on eligible payments.

Industry guidelines in Japan require online businesses to use [3D Secure (3DS)](https://docs.stripe.com/payments/3d-secure.md) by the end of March 2025. For more information about the guidelines, see the [Stripe Support article](https://support.stripe.com/questions/3ds-mandate-in-japan).

> #### Compliance
> 
> To comply with the [Credit Card Security Guidelines](https://support.stripe.com/questions/3ds-mandate-in-japan), your transactions must meet the applicable exemption criteria and you must follow any relevant operational steps before you enable exemptions.

In cases where the guidelines allow exemptions, Stripe doesn’t force 3DS on your payments.

In general, Stripe attempts to process a 3DS authentication on all cards at least once, either when the card is saved or when it’s first used. Stripe doesn’t require 3DS on payments made using cards that are already 3DS authenticated.

> When payments are made without 3DS by using an exemption, liability shift for fraudulent payments doesn’t apply. If you want to apply 3DS liability shift to 3DS-exempt payments, you must request 3DS by setting `request_three_d_secure` to `any` in your PaymentIntent or SetupIntent.

| Category | Description |
| --- | --- |
| Existing cards | Cards entered before Apr 1, 2025, or that were migrated to Stripe from other processors, are treated as if they were previously authenticated with 3DS. |
| Situations where 3DS isn’t possible | Stripe doesn’t automatically use 3DS for:

- Debit cards and prepaid cards
- Apple Pay and Google Pay
- [MOTO payments](https://support.stripe.com/questions/mail-order-telephone-order-\(moto\)-transactions-when-to-categorize-transactions-as-moto)

If any of the following cases apply to your integration, you must request enablement by contacting [Stripe Support](https://support.stripe.com/contact/email).

- You don’t use Stripe Customer objects. For example, you create payments with raw card numbers.
- You store and authenticate cards outside of Stripe.
- You process payments from devices that don’t support 3DS, such as game consoles or smart speakers. |
| [Customer-Initiated Transactions (CIT)](https://docs.stripe.com/payments/cits-and-mits.md)

(For example, saving a card on an e-commerce website for later purchases) | - Saving a card by creating a SetupIntent with `usage=on_session` doesn’t use 3DS unless you [request it](https://docs.stripe.com/api/setup_intents/object.md#setup_intent_object-payment_method_options-card-request_three_d_secure).
- If you don’t authenticate a card with 3DS when you save it, the first payment with that card requires 3DS.
- After a saved card is authenticated with 3DS, Stripe treats it as exempt and doesn’t force 3DS on future payments with that card. However, your integration must conduct a risk analysis at the time of each subsequent payment and request 3DS if the analysis determines that it’s appropriate. You can use [Stripe Radar](https://stripe.com/radar) to conduct the risk analysis.
- Design your customer login process to meet at least two of the following five [Credit Card Transactions Security Measures Council Security Checklist](https://support.stripe.com/questions/japan-security-checklist) requirements. If it doesn’t, you must manually request 3DS for each payment by setting [request_three_d_secure](https://docs.stripe.com/api/payment_intents/object.md#payment_intent_object-payment_method_options-card-request_three_d_secure) to `any`.
  - Restrict access from suspicious IP addresses, to counter attacks from overseas.
  - Limit login attempts, to prevent account password cracking.
  - Authenticate users through two-factor authentication or a similar measure, to notify users of fraudulent login attempts.
  - Send email or SMS notifications, throttle attempts, or take other similar measures when your customer logs in.
  - Use “device fingerprinting” or similar measures. |
| [Merchant-Initiated Transactions (MIT)](https://docs.stripe.com/payments/cits-and-mits.md), including Stripe Billing | - If you’re saving a card, you must create a SetupIntent with `usage=off_session`, which requires 3DS.
- If you authenticate a card with 3DS when saving it, future Merchant-Initiated Transaction (MIT) payments using that card don’t require 3DS.
- If any change to a contract, service, or product requires customer approval, the associated payment must be customer-initiated ([CIT](https://docs.stripe.com/payments/cits-and-mits.md)) and must [explicitly request 3DS](https://docs.stripe.com/api/payment_intents/object.md#payment_intent_object-payment_method_options-card-request_three_d_secure). |
| [Link](https://docs.stripe.com/payments/link.md) payments | - Payments with Link are exempted if the card has successfully been authenticated with 3DS before. This exemption is possible because Link's login process implements the following measures:
  - Limits login attempts to prevent account password cracking.
  - Sends email or SMS notifications, throttle attempts, or take other similar measures when your customer logs in. |
