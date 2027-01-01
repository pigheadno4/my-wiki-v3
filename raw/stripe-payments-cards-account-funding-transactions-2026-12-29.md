<!-- Source URL: https://docs.stripe.com/payments/cards/account-funding-transactions -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Account Funding Transactions (AFTs)

Transfer funds between accounts using a card.

> #### Preview feature
> 
> To use Account Funding Transactions (AFTs), you must meet the Stripe eligibility requirements. These include IC+ pricing, a dedicated Stripe account team, and a supported merchant category code (MCC). Contact your account team to check your eligibility. Stripe reviews each request and, if you qualify, completes financial partner registration before you can process live AFTs.

Use an AFT when you pull funds from one account using a card and transfer them to a non-merchant account without a purchase of goods or services. This applies when you use a card to top up a neobank balance, load a prepaid card or stored-value wallet, fund an investment account, buy cryptocurrency, send a remittance, or make a person-to-person transfer.

## Before you begin

- Review the [compliance, costs, and limits](https://docs.stripe.com/payments/account-funding-transactions/overview.md) for AFTs, including the amount and velocity limits.
- If you haven’t used the Payment Intents API before, review how to [create](https://docs.stripe.com/api/payment_intents/create.md) and [confirm](https://docs.stripe.com/api/payment_intents/confirm.md) a PaymentIntent.
- AFTs are a preview feature. Use an [SDK](https://docs.stripe.com/sdks.md) or set the `Stripe-Version` header to a preview API version.
- Review the [sender and beneficiary requirements](https://docs.stripe.com/payments/cards/account-funding-transactions.md#sender-beneficiary-requirements) for the card networks and regions you support. Missing sender or beneficiary details make network declines more likely, so plan to collect them during your checkout or onboarding flow.

## Process pull-fund transactions as AFTs 

Card networks require you to process these pull-fund transactions as AFTs, not as purchases. Identify each transaction as an AFT and include all data the network requires.

> If you process AFTs on Stripe, you’re responsible for complying with all applicable laws and card network rules. Non-compliance can result in fines or penalties. You’re fully responsible for any fines, penalties, or losses that result from failing to meet applicable requirements. This page provides general guidance, not legal, tax, accounting, or other professional advice. Consult a qualified professional if you’re unsure about your obligations.

Card networks might require businesses with certain merchant category codes (MCCs) to process transactions as AFTs. Most businesses that use AFTs have one of these MCCs: 4829, 6012, 6051, 6211, 6538, or 6540. Contact your Stripe account team if you have questions about your MCC.

AFTs are available to businesses in the following countries:

| Card network | Available countries |
| --- | --- |
| Visa | Visa’s [Europe region](https://docs.stripe.com/payments/cards/account-funding-transactions.md#sender-beneficiary-requirements), Australia, Canada, Hong Kong, Japan, Malaysia, New Zealand, Singapore, the United Arab Emirates, and the US |
| Mastercard | The European Economic Area (EEA), Australia, Canada, Hong Kong, Japan, Malaysia, New Zealand, Singapore, the United Arab Emirates, the UK, and the US |

## Sandbox and live mode 

To process AFTs in live mode, ask your Stripe account team to confirm your eligibility. Stripe must approve your access and complete the required financial partner registration. Until then, live mode AFT requests return an error, even if your integration works in a sandbox or in test mode.

> After Stripe completes your onboarding, go to **Settings** > **Account features and previews** > **Account funding transactions** in the Dashboard to find your AFTs.

You don’t need to wait to start building. You can create AFTs in a sandbox or in test mode without any setup.

## Create a PaymentIntent with funding details [Server-side]

When you create the PaymentIntent, set [transaction_type](https://docs.stripe.com/api/payment_intents/create.md?api-version=preview#create_payment_intent-payment_details-money_services-transaction_type) to `account_funding` and provide the sender and beneficiary details. Use `account_funding` for any payment that might fund an account, even if you’re unsure whether the card network requires an AFT.

See the [sender and beneficiary requirements](https://docs.stripe.com/payments/cards/account-funding-transactions.md#sender-beneficiary-requirements) for the fields your card network and region require. The following example includes the fields Visa requires for a domestic transaction in its Europe region.

```curl
# payment_details[money_services]: Add the fields your card network and region require
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-06-24.preview" \
  -d amount=10000 \
  -d currency=eur \
  -d "payment_method={{PAYMENT_METHOD_ID}}" \
  -d "payment_details[money_services][transaction_type]=account_funding" \
  -d "payment_details[money_services][beneficiary_details][given_name]=Jane" \
  -d "payment_details[money_services][beneficiary_details][surname]=Doe" \
  --data-urlencode "payment_details[money_services][beneficiary_details][email]=jane.doe@example.com" \
  -d "payment_details[money_services][account_funding][sender_details][given_name]=John" \
  -d "payment_details[money_services][account_funding][sender_details][surname]=Smith"
```

If you omit `transaction_type`, Stripe processes the payment as a standard purchase.

## Confirm and capture the payment [Server-side]

By default, Stripe captures the payment when you confirm the PaymentIntent.

```curl
curl https://api.stripe.com/v1/payment_intents/{{PAYMENT_INTENT_ID}}/confirm \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-06-24.preview" \
  --data-urlencode "return_url=https://example.com/return"
```

To authorize the payment first and capture it later, set [capture_method](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-capture_method) to `manual` when you create the PaymentIntent. When you’re ready to complete the AFT, capture the payment:

```curl
curl -X POST https://api.stripe.com/v1/payment_intents/{{PAYMENT_INTENT_ID}}/capture \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-06-24.preview"
```

To learn more, see [Place a hold on a payment method](https://docs.stripe.com/payments/place-a-hold-on-a-payment-method.md).

## Check how the payment was processed [Server-side]

A card network might process a payment you create as an AFT as a standard purchase because of network rules or processing constraints. To verify how the network processed the payment, check [payment_method_details.card.account_funding.status](https://docs.stripe.com/api/charges/object.md?api-version=preview#charge_object-payment_method_details-card-account_funding-status) on the `Charge`. The PaymentIntent doesn’t include the `Charge` by default. To include it, [expand](https://docs.stripe.com/expand.md) `latest_charge` when you retrieve the PaymentIntent:

```curl
curl -G https://api.stripe.com/v1/payment_intents/{{PAYMENT_INTENT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-06-24.preview" \
  -d "expand[]=latest_charge"
```

A `status` of `enabled` means the payment was processed as an AFT. A `status` of `disabled` means the payment was processed as a standard purchase.

```json
{
  "id": "pi_123",
  "object": "payment_intent",
  "amount": 10000,
  "currency": "eur",
  "status": "succeeded",
  "payment_details": {
    "money_services": {
      "transaction_type": "account_funding",
      "beneficiary_details": {
        // echo back beneficiary details from request
      },
      "account_funding": {
        "sender_details": {
          // echo back sender details from request
        }
      }
    }
  },
  "latest_charge": {
    "id": "ch_123",
    "payment_method_details": {
      "card": {
        "account_funding": {
          "status": "enabled"
        }
      }
    }
  }
}
```

## Process cryptocurrency transactions as AFTs 

Process both direct card purchases of cryptocurrency and card transactions that fund a wallet or exchange balance for later cryptocurrency purchases as AFTs. Set `transaction_type` to `account_funding` in both cases.

For all transactions that involve the purchase of cryptocurrency, you must specify a [digital_asset_category](https://docs.stripe.com/api/payment_intents/create.md?api-version=preview#create_payment_intent-payment_method_options-card-payment_details-money_services-account_funding-digital_asset_category) to classify the type of digital asset purchased and pass `account_funding` in the [transaction_type](https://docs.stripe.com/api/payment_intents/create.md?api-version=preview#create_payment_intent-payment_details-money_services-transaction_type).

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-06-24.preview" \
  -d amount=500000 \
  -d currency=usd \
  -d "payment_method={{PAYMENT_METHOD_ID}}" \
  -d "payment_details[money_services][transaction_type]=account_funding" \
  -d "payment_details[money_services][beneficiary_details][given_name]=Jane" \
  -d "payment_details[money_services][beneficiary_details][surname]=Doe" \
  -d "payment_method_options[card][payment_details][money_services][account_funding][digital_asset_category]=blockchain_native"
```

See the [API reference](https://docs.stripe.com/api/payment_intents/create.md?api-version=preview#create_payment_intent-payment_method_options-card-payment_details-money_services-account_funding-digital_asset_category) for supported `digital_asset_category` values.

## Unsupported card features 

AFTs don’t support the following card features:

- [Multicapture](https://docs.stripe.com/payments/multicapture.md)
- [Overcapture](https://docs.stripe.com/payments/overcapture.md)
- [Incremental authorization](https://docs.stripe.com/payments/incremental-authorization.md)
- [Extended authorization](https://docs.stripe.com/payments/extended-authorization.md)
- [Industry metadata](https://docs.stripe.com/industry-metadata.md) for car rentals, flights, and lodging

If you request one of these features on an AFT, Stripe returns an error with the [payment_intent_invalid_parameter](https://docs.stripe.com/error-codes.md#payment-intent-invalid-parameter) code. The error message names the unsupported feature, for example: `You cannot use multicapture with account funding transactions.`

## Test your integration

Test AFTs in a sandbox or in test mode. You can verify:

- Manual capture flows (authorize, then capture)
- The [status](https://docs.stripe.com/api/charges/object.md?api-version=preview#charge_object-payment_method_details-card-account_funding-status) value on the Charge response

Use the following Visa and Mastercard test cards to simulate different AFT outcomes.

| Test card | Description |
| --- | --- |
| Visa: 4000000000000150 | Simulates a successful AFT. The `status` returns `enabled`. |
| Visa: 4000000000000135 | Simulates an AFT downgraded to a standard purchase. The `status` returns `disabled`, even when the account is configured for Visa AFT. |
| Mastercard: 5008877469405965 | Simulates a successful AFT. The `status` returns `enabled`. |

A working sandbox or test mode integration doesn’t mean your account can process live AFTs. See [Sandbox and live mode](https://docs.stripe.com/payments/cards/account-funding-transactions.md#sandbox-and-live-mode).

## Sender and beneficiary requirements 

The sender provides the external card account that funds the transaction. The beneficiary receives the funds. The card issuer might decline an AFT if required sender or beneficiary details are missing. For a complete list of supported fields, see [sender details](https://docs.stripe.com/api/payment_intents/create.md?api-version=preview#create_payment_intent-payment_details-money_services-account_funding-sender_details) and [beneficiary details](https://docs.stripe.com/api/payment_intents/create.md?api-version=preview#create_payment_intent-payment_details-money_services-beneficiary_details) in the API reference.

Use the selectors to find the requirements for your card network and transaction type. For example, Visa doesn’t require sender or beneficiary details for an AFT if your business, acquirer, and card issuer are all in the US.

To avoid writing separate logic for each network, send all fields required across the networks and transaction types your integration supports.

#### Card network - Visa

#### Domestic (non-Europe)

Visa classifies an AFT as domestic in the non-Europe region1 when the acquirer, business, and card issuer are all in the same country outside Visa’s Europe region.

| **Beneficiary details** | **Sender details** |
| --- | --- |
| Beneficiary data isn’t required | Sender data isn’t required |

1 Visa’s non-Europe region covers all countries and territories outside its Europe region. The Europe region includes Andorra, Austria, Bear Island, Belgium, Bulgaria, Channel Islands, Croatia, Cyprus, Czech Republic, Denmark, Estonia, Faroe Islands, Finland (including Aland Islands), France (including French Guiana, Guadeloupe, Martinique, Mayotte, Reunion, Saint Barthelemy, Saint Martin, Saint Pierre and Miquelon), Germany, Gibraltar, Greece, Greenland, Hungary, Iceland, Republic of Ireland, Isle of Man, Israel, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Monaco, Netherlands, Norway, Poland, Portugal (including Azores, Madeira), Romania, San Marino, Slovakia, Slovenia, Spain (including Canary Islands, Ceuta, Melilla), Sweden, Switzerland, Türkiye, United Kingdom, and Vatican City.

#### Domestic (Europe)

Visa classifies an AFT as domestic in the Europe region1 when the acquirer, business, and card issuer are all in the same country within Visa’s Europe region.

| **Beneficiary details** | **Sender details** |
| --- | --- |
| Stripe requires the following beneficiary data: - `given_name` - `surname` - `email` or `phone` | Stripe requires the following sender data: - `given_name` - `surname` |

1 The Europe region includes: Andorra, Austria, Bear Island, Belgium, Bulgaria, Channel Islands, Croatia, Cyprus, Czech Republic, Denmark, Estonia, Faroe Islands, Finland (including Aland Islands), France (including French Guiana, Guadeloupe, Martinique, Mayotte, Reunion, Saint Barthelemy, Saint Martin, Saint Pierre and Miquelon), Germany, Gibraltar, Greece, Greenland, Hungary, Iceland, Republic of Ireland, Isle of Man, Israel, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Monaco, Netherlands, Norway, Poland, Portugal (including Azores, Madeira), Romania, San Marino, Slovakia, Slovenia, Spain (including Canary Islands, Ceuta, Melilla), Sweden, Switzerland, Türkiye, United Kingdom, and Vatican City.

#### Cross-border

Visa classifies an AFT as cross-border if the acquirer, business, and card issuer aren’t all in the same country, even if all three are in Visa’s Europe region. For example, an AFT with a French acquirer, a French business, and a German card issuer is cross-border.

For Visa, US-based businesses can’t initiate cross-border AFTs to pull funds into the US, but non-US-based businesses can initiate cross-border AFTs to pull funds from US issued cards.

| **Beneficiary details** | **Sender details** |
| --- | --- |
| Stripe requires the following beneficiary data: - `given_name` - `surname` - `email` or `phone` - For cross-border transactions where the beneficiary or sender country is Canada, or the card issuer is in Australia, New Zealand, or South Pacific territories: 2   - `address.line1`   - `address.city`   - `address.state`   - `address.country`   - `address.postal_code` | Stripe requires the following sender data: - `given_name` - `surname` - `address.line1` - `address.city` - `address.state` (only if the sender country is Canada or the US) - `address.country` - `date_of_birth` |

2 American Samoa, Cook Islands, Fiji, French Polynesia, Guam, Kiribati, Marshall Islands, Federated States of Micronesia, Nauru, New Caledonia, Niue, Northern Mariana Islands, Palau, Papua New Guinea, Pitcairn Islands, Samoa, Solomon Islands, Tokelau, Tonga, Tuvalu, Vanuatu, and Wallis and Futuna.

#### Card network - Mastercard

#### Domestic

Mastercard classifies an AFT as domestic when the acquirer, business, and card issuer are all in the same country.

| **Beneficiary details** | **Sender details** |
| --- | --- |
| Stripe requires the following beneficiary data: - `given_name` - `surname` - `address.state` (if the beneficiary country is Canada or the US) - If the beneficiary isn’t the same as the sender, one of the following:   - `email`   - `phone`   - `account_reference` - If the beneficiary is the same as the sender, one of the following:   - `account_reference` | Sender data isn’t required. |

#### Cross-border

For cross-border Mastercard AFTs, the sender’s address or the funding account must be within the acquirer’s area of use.

Mastercard classifies an AFT as cross-border if the acquirer, business, and card issuer aren’t all in the same country, even if all three are in the Europe region. For example, an AFT with a French acquirer, a French business, and a German card issuer is cross-border.

You’re responsible for complying with Mastercard’s network rules when you process AFTs.

| **Beneficiary details** | **Sender details** |
| --- | --- |
| Stripe requires the following beneficiary data: - `given_name` - `surname` - `address.state` (only if the beneficiary country is Canada or the US) - `address.country` - If the beneficiary isn’t the same as the sender, one of the following:   - `email`   - `phone`   - `account_reference` - If the beneficiary is the same as the sender, one of the following:   - `account_reference` | Sender data isn’t required. |
