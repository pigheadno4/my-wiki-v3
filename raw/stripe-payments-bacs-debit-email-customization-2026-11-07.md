<!-- Source URL: https://docs.stripe.com/payments/bacs-debit/email-customization -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Bacs Direct Debit email notification requirements

Design and send your own Bacs Direct Debit notification emails.

If you send your own Bacs Direct Debit notification emails, you must meet the requirements on this page, including notifying customers when payment details are initially collected and 2 days before a payment is collected. There are three notification types for different scenarios:

| Email | Description |
| --- | --- |
| Confirmation of signup | Sent when payment details are initially collected and payment is to be collected more than one month later |
| Advanced notice | Sent 2 days before payment is to be collected, for every payment * |
| Confirmation of signup incorporating Advanced notice | Sent when payment details are initially collected if the first payment is to be collected within one month of collecting the mandate |

\* If you’re charging a recurring amount where both the charge amount and schedule is unchanging then only one advanced notice email is required and it must be sent before the first payment. This is often a reason why users choose to send their own Bacs email notifications: to reduce the overall number of emails they send their customers.

## Approval process

To turn off Stripe’s Bacs Direct Debit notification emails, you must have a custom service user number (SUN) assigned to your account. [Contact us](https://support.stripe.com/contact) if you need help meeting this prerequisite.

To send your own Bacs Direct Debit notification emails, follow these steps:

1. [Contact us](https://support.stripe.com/contact) with screenshots of your email designs for approval.
2. After Stripe approves your designs and you’re ready to send notifications that meet these requirements, check the Bacs Direct Debit setting in the [Stripe Dashboard email settings](https://dashboard.stripe.com/account/emails). If Stripe notifications are enabled, turn them off.

## Confirmation of signup

Bacs Direct Debit requires that the following information be included on a Confirmation of signup email notification:

- A heading advising confirmation of the setup of a Direct Debit Instruction
- Wording advising the payer to check the details contained in the email
- The payer’s account name
- The last 4 numbers of the payer’s account number with the leading digits masked
- The payer’s bank sort code
- Your customized Business Display Name
- Your contact telephone number and email address
- Advice of right to cancel
- The [mandate reference](https://docs.stripe.com/api/mandates/object.md#mandate_object-payment_method_details-bacs_debit-reference)
- The unedited [Stripe Direct Debit Guarantee](https://stripe.com/legal/bacs-direct-debit-guarantee), including the Direct Debit logo

The Confirmation of signup email must be sent as soon as you’ve collected payment details from your customer. Send this email when you receive the [checkout.session.completed](https://docs.stripe.com/api/events/types.md#event_types-checkout.session.completed) event for a payment method of type `bacs_debit`.

The following example Confirmation of signup email for a fictional company, named Rocket Rides, can be used as a reference for creating your own email:
![](https://docs.stripecdn.com/a3f31416957b164e2ce7925630479e3d2b327931a68605fea7549a92c3bff6d2.png)

## Advanced notice

Bacs Direct Debit requires that the following information be included on an Advanced notice email notification:

- The total amount of the Direct Debit to be debited from the payer’s account
- The Direct Debit due date (day, month, and year)—this will be 2 business days after the PaymentIntent is created in Stripe
- The Frequency of Direct Debit collection—only required when charging an unchanging, recurring amount and you won’t be sending an advanced notice email for each charge
- The [mandate reference](https://docs.stripe.com/api/mandates/object.md#mandate_object-payment_method_details-bacs_debit-reference)
- Your customized Business Display Name
- Your contact telephone number and email address

The Advanced notice email must be sent 2 days before you charge your customer. Send this email when you receive a [payment_intent.processing](https://docs.stripe.com/api/events/types.md#event_types-payment_intent.processing) event with a payment method of type `bacs_debit`. If you’re collecting a mandate and payment at the same time, and have opted not to send the combined Confirmation of signup incorporating an Advanced notice email, then you must wait until the mandate is accepted to send the Advanced notice email. A mandate is accepted when you receive a [mandate.updated](https://docs.stripe.com/api/events/types.md#event_types-mandate.updated) event with a [payment_method_details.type](https://docs.stripe.com/api/mandates/object.md#mandate_object-payment_method_details-type) set to `bacs_debit` and [payment_method_details.bacs_debit.network_status](https://docs.stripe.com/api/mandates/object.md#mandate_object-payment_method_details-bacs_debit-network_status) updated from `pending` to `accepted`.

The following example Advanced notice email for a fictional company, named Rocket Rides, can be used as a reference for creating your own email:
![](https://docs.stripecdn.com/97035a63ffa5f0412dd3ee4cad8542dcc0dfc4bdc0d6a7e6e7dec27dd54063c9.png)

## Confirmation of signup incorporating an Advanced notice

The Confirmation of signup and Advanced notice email notifications can only be sent as a single email when the first payment will be collected within one month of the mandate being collected.

Bacs Direct Debit requires that the following information be included on an Confirmation of signup email notification that incorporates an advanced notice:

- A heading advising confirmation of the setup of a Direct Debit Instruction and the future payment schedule
- Wording advising the payer to check the details contained in the email
- The payer’s account name
- The last 4 numbers of the payer’s account number with the leading digits masked
- The payer’s bank sort code
- Your customized Business Display Name
- Your contact telephone number and email address
- Advice of right to cancel
- The [mandate reference](https://docs.stripe.com/api/mandates/object.md#mandate_object-payment_method_details-bacs_debit-reference)
- The unedited [Stripe Direct Debit Guarantee](https://stripe.com/legal/bacs-direct-debit-guarantee), including the Direct Debit logo
- The total amount of the Direct Debit to be debited from the payer’s account
- The Direct Debit due date (day, month, and year)—this will be 2 business days after the PaymentIntent is created in Stripe
- The Frequency of Direct Debit collection—only required when charging an unchanging, recurring amount and you won’t be sending an advanced notice email for each charge

The Confirmation of signup email incorporating Advanced notice must be sent as soon as you’ve collected payment details from your customer. Send this email when you receive the [checkout.session.completed](https://docs.stripe.com/api/events/types.md#event_types-checkout.session.completed) event for a payment method of type `bacs_debit`.
