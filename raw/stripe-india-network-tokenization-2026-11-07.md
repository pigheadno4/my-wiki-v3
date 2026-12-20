<!-- Source URL: https://docs.stripe.com/india-network-tokenization -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# India network tokenization

Learn how the Reserve Bank of India (RBI) card on file tokenization guidelines affect you and how to use Stripe Managed Customer Consent collection.

The Reserve Bank of India (RBI) issued a [directive](https://rbi.org.in/Scripts/NotificationUser.aspx?Id=11822&Mode=0) to the issuing banks and card networks for the non-storage of card credentials by Payment Aggregators, Payment Gateways, and Businesses in the India payments ecosystem. The RBI mandates card on file (CoF) tokenization through the card networks. This means:

- To store an India-issued customer card for future use for domestic India businesses, Stripe must tokenize the card with the card network (Visa/Mastercard).
- Customers must provide explicit consent to allow the tokenization and storage of the card on Stripe’s system.
- For users who don’t want to build their own custom checkout flow for collecting customer consent, Stripe provides a Stripe-managed customer consent flow by default.

Businesses, Payment Aggregators (PAs), Payment Gateways (PGs), and acquiring banks can no longer store customer card information. Network tokenization and issuer tokenization is the only applicable way forward for the industry and the RBI.

## Regulatory requirements

You must adhere to these requirements to implement tokenization:

- Scope a Token to a Merchant, Customer Card, and Token Requestor.
- Take explicit user consent and Additional Factor of Authentication before generating a Token.
- As the Merchant, you’re required to give the customer an option to de-register their Token from the Merchant platform.
- During transactions, make available to a Merchant only the last 4 digits of the customer card, Issuer Bank name, and card network (visible on the Stripe Dashboard for payments).

> This applies only to India domestic businesses for domestic transactions. International businesses on Stripe aren’t contracted with Stripe India or bound by these requirements. Cards won’t be automatically tokenized.

## Tokenize customer cards

Tokenization minimally impacts the end customer. To convert their cards into a token, a customer must give you consent during payment for a transaction. This applies to new and saved card consent flows.

You can use Stripe Managed Customer Consent to collect customer consent on your behalf. Stripe will automatically prompt the customer for consent before proceeding to 3D Secure authentication.

If you want to create a custom consent flow, you can opt out of Stripe Managed Customer Consent. To do so, go to [Card Storage Consent](https://dashboard.stripe.com/settings/card_storage_consent) under Compliance in the Dashboard.

If you opt out, you must collect customer consent and only save card details for future use on the `Customer` object if the cardholder gives consent in your checkout consent flow.
![](https://b.stripecdn.com/docs-statics-srv/assets/customer-consent-modal.572ebac5cbeffb8ef134486758d7ae4b.png)

Stripe Managed Consent Collection Experience
![](https://b.stripecdn.com/docs-statics-srv/assets/dashboard-toggle.519b55eff7a68a73d02a4ec549343209.png)

Opting out of Stripe Managed Consent Collection

Customers who have tokenized their cards will see only the last 4 digits of their saved cards.

## Collect card information for customers that opt out of tokenization

Customers who choose not to tokenize their cards must enter their 16 digit card number, expiration, and CVC for all card transactions.

If you have a direct API integration and don’t currently collect CVC in your checkout flow, you must add it to your integration to continue accepting payments. When you’re collecting payment method details, populate the [CVC field](https://docs.stripe.com/api/payment_methods/create.md#create_payment_method-card-cvc).

## More information

For more details on the updated requirements to have a compliant integration with Stripe, see [Saving cards in India](https://support.stripe.com/questions/guide-for-saving-cards-in-india).

Contact us using the form at [Stripe support](https://support.stripe.com) if you have any questions or need help with understanding how to comply with the regulations.
