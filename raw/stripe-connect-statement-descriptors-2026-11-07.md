<!-- Source URL: https://docs.stripe.com/connect/statement-descriptors -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Set statement descriptors for connected accounts

Learn how statement descriptors work for charges with Connect.

Statement descriptors explain charges or payments on bank statements and include information that banks and card networks require to help customers understand their statements. Familiarize yourself with the [requirements for statement descriptors](https://docs.stripe.com/get-started/account/statement-descriptors.md).

## Set the static component for a connected account

Statement descriptors contain a static component and, optionally, a dynamic part. The static component can mean that either:

- The entire statement descriptor is static ([settings.payments.statement_descriptor](https://docs.stripe.com/api/accounts/object.md#account_object-settings-payments-statement_descriptor)).
- The first half of the statement descriptor is static ([settings.card_payments.statement_descriptor_prefix](https://docs.stripe.com/api/accounts/object.md#account_object-settings-card_payments-statement_descriptor_prefix)) and the second half is dynamically set from the payment.

Your platform and connected accounts with the `card_payments` capability must have a statement descriptor that’s at least 5 characters in length. You can also define an optional statement descriptor prefix. For a given payment, the statement descriptor of the platform or the connected account applies depending on [the charge type](https://docs.stripe.com/connect/charges.md).

The statement descriptor is set in one of the following ways:

- With a [create or update account](https://docs.stripe.com/api/accounts.md) API call
- During Stripe-hosted or embedded onboarding
- Through the full Stripe Dashboard or Express Dashboard

Connected accounts with *access to a Stripe-hosted dashboard* (Platforms can provide connected accounts with access to the full Stripe Dashboard or the Express Dashboard. Otherwise, platforms build an interface for connected accounts using embedded components or the Stripe API) can update their own statement descriptor settings.

You can prefill an account’s statement descriptor and prefix when you call the [create account](https://docs.stripe.com/api/accounts/create.md) endpoint. During Stripe-hosted or embedded onboarding, If `settings.payments.statement_descriptor` isn’t set, Stripe generates it by concatenating the following strings:

1. `business_profile.name`
2. “doing business as”
3. `business_profile.url`
4. the legal entity name (either `individual.first_name` + `individual.last_name` or `company.name`).

If `settings.payments.statement_descriptor_prefix` isn’t prefilled, Stripe sets it using the first 10 characters of the statement descriptor.

If the required information isn’t available, Stripe-hosted or embedded onboarding prompts the account to set its own statement descriptor and prefix.

After onboarding an account that doesn’t have access to the full Stripe Dashboard, you can update its `settings.payments.statement_descriptor` and `settings.card_payments.statement_descriptor_prefix` by calling the [update account](https://docs.stripe.com/api/accounts/update.md) endpoint.

For accounts where the platform handles onboarding, you must set their statement descriptor.

#### With controller properties

```curl
curl https://api.stripe.com/v1/accounts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "controller[stripe_dashboard][type]=none" \
  -d "controller[fees][payer]=application" \
  -d "controller[losses][payments]=application" \
  -d "controller[requirement_collection]=application" \
  -d country=US \
  -d business_type=company \
  -d "business_profile[name]=Runners Club" \
  -d "capabilities[card_payments][requested]=true" \
  -d "capabilities[transfers][requested]=true" \
  -d "settings[payments][statement_descriptor]=RUNNERS CLUB"
```

#### With account type

```curl
curl https://api.stripe.com/v1/accounts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d type=custom \
  -d country=US \
  -d business_type=company \
  -d "business_profile[name]=Runners Club" \
  -d "capabilities[card_payments][requested]=true" \
  -d "capabilities[transfers][requested]=true" \
  -d "settings[payments][statement_descriptor]=RUNNERS CLUB"
```

If you update an account’s `business_profile.name`, `business_profile.url`, or the name of the company or individual and the existing statement descriptor is based on lower precedence data, Stripe automatically resets the statement descriptor to match the higher precedence value. For example, if the statement descriptor is automatically set based on the URL, then you set or update  `business_profile.name`, Stripe resets the statement descriptor to match the business profile name. If the statement descriptor is automatically set based on `business_profile.name`, and you set or update the name of the company or individual, the statement descriptor doesn’t reset because `business_profile.name` has higher precedence. The precedence order is `business_profile.name`, `business_profile.url`, then the name of the company or individual.

Any update to an account’s full statement descriptor causes Stripe to automatically set the statement descriptor prefix to a shortened version of the updated statement descriptor, even if the previous prefix is manually set.

## Statement descriptor usage

The full statement descriptor is provided to the bank or card network processing the payment. Only the first 22 characters of the full statement descriptor are sent for card payments.

The customer’s statement uses the platform account’s [static component](https://docs.stripe.com/connect/statement-descriptors.md#set-the-static-component-for-a-connected-account) for the following charge types:

- Destination charges without `on_behalf_of`
- Separate charges and transfers without `on_behalf_of`

The customer’s statement uses the connected account’s [static component](https://docs.stripe.com/connect/statement-descriptors.md#set-the-static-component-for-a-connected-account) for the following charge types:

- Direct charges
- Destination charges with `on_behalf_of`
- Separate charges and transfers with `on_behalf_of`

Using the static component from a connected account requires the account to have the `card_payments` capability.

> For API versions `2019-02-19` and later, the [statement_descriptor](https://docs.stripe.com/api/charges/create.md#create_charge-statement_descriptor) parameter of `/v1/charges` is treated as the dynamic component, and is equivalent to providing `statement_descriptor_suffix`.
> 
> If both `statement_descriptor_suffix` and `statement_descriptor` are provided, only `statement_descriptor_suffix` is used.
> 
> For API versions prior to `2019-02-19`, the statement descriptor parameters on `/v1/charges` are ignored and the platform’s static statement descriptor is used.

Along with a statement descriptor, additional information about the business is sent to display on the customer’s statement (for example, address, email, phone, and URL). The additional information defaults to the support properties of the account’s [business_profile](https://docs.stripe.com/api/accounts/object.md#account_object-business_profile). If a support field isn’t provided, the platform support field is used. If the platform support field isn’t available, the account’s identity information is provided instead.

### on_behalf_of behaviors  

For charges with `on_behalf_of` set, statement descriptor and business information are first looked up from the specified account. If that information isn’t set, the platform’s information is used.

- If the charge has a dynamic component, the connected account’s [settings.card_payments.statement_descriptor_prefix](https://docs.stripe.com/api/accounts/object.md#account_object-settings-payments-statement_descriptor_prefix) static component is used. If the connected account doesn’t have a statement descriptor prefix set, the platform’s statement descriptor prefix is used instead.
- If the connected account’s business profile information isn’t set, the platform’s information is used instead (first the platform’s business profile, then the platform’s identity information). For example, if the connected account doesn’t have a `support_phone` set, the platform’s `support_phone` or identity phone number is provided.

If you use a dynamic suffix on a charge that uses the connected account’s static descriptor, we recommend setting a prefix to on the connected account so the complete statement descriptor appears as intended.

#### With controller properties

```curl
curl https://api.stripe.com/v1/accounts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "controller[stripe_dashboard][type]=none" \
  -d "controller[fees][payer]=application" \
  -d "controller[losses][payments]=application" \
  -d "controller[requirement_collection]=application" \
  -d country=US \
  -d business_type=company \
  -d "capabilities[card_payments][requested]=true" \
  -d "capabilities[transfers][requested]=true" \
  -d "settings[card_payments][statement_descriptor_prefix]=RUNCLUB"
```

#### With account type

```curl
curl https://api.stripe.com/v1/accounts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d type=custom \
  -d country=US \
  -d business_type=company \
  -d "capabilities[card_payments][requested]=true" \
  -d "capabilities[transfers][requested]=true" \
  -d "settings[card_payments][statement_descriptor_prefix]=RUNCLUB"
```

The static prefix must contain between 2 and 10 characters, inclusive. Card networks receive only the first 22 characters (including the `*` symbol and the space that concatenates the static prefix and dynamic suffix) of the complete statement descriptor.

Set both the descriptor and the prefix for flexibility in setting statement descriptors on charges. If the statement descriptor is set on card charges and no prefix is set, Stripe truncates the account statement descriptor as needed to set the prefix value.

## Set a dynamic suffix for connected account charges 

Dynamic suffixes are supported only for card charges by using the PaymentIntents [statement_descriptor_suffix](https://docs.stripe.com/api/payment_intents/object.md?api-version=preview) parameter. You can read more about [dynamic suffixes](https://docs.stripe.com/get-started/account/statement-descriptors.md#dynamic) or see the concatenated statement descriptors in the [Dashboard](https://dashboard.stripe.com/settings/public).

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTEDACCOUNT_ID}}" \
  -d amount=1000 \
  -d currency=usd \
  -d "automatic_payment_methods[enabled]=true" \
  -d "statement_descriptor_suffix=Custom suffix"
```

## Override the default statement descriptor

### One-time payments

You can override the static statement descriptor for a non-card payment by specifying a value for [statement_descriptor](https://docs.stripe.com/api/payment_intents/object.md#payment_intent_object-statement_descriptor) when you create the `PaymentIntent`.

For card payments, you can’t specify the `statement_descriptor`. You can only specify the `statement_descriptor_suffix`.

### Subscriptions and invoices

Because Stripe creates subscription charges automatically, you can’t set the `statement_descriptor` or `statement_descriptor_suffix` on the associated `PaymentIntent`. To override the default statement descriptor for a subscription or invoice payment, you can do one of the following:

- Update the `Invoice` to specify the [statement_descriptor](https://docs.stripe.com/api/invoices/update.md#update_invoice-statement_descriptor).
- Specify the `statement_descriptor` when you [create](https://docs.stripe.com/api/products/create.md#create_product-statement_descriptor) or [update](https://docs.stripe.com/api/products/update.md#update_product-statement_descriptor) a `Product`.

> #### Updating invoices
> 
> Normally, you can’t edit finalized [subscription invoices](https://docs.stripe.com/billing/invoices/subscription.md). If you want to add a custom statement descriptor to a subscription invoice, set the `Subscription`’s [collection_method](https://docs.stripe.com/api/subscriptions/create.md#create_subscription-collection_method) to `send_invoice`. You might also need to set the `Invoice`’s [auto_advance](https://docs.stripe.com/api/invoices/update.md#update_invoice-auto_advance) to false.

When creating a subscription payment, Stripe selects the statement descriptor in the following order of precedence:

1. Defined on the `Invoice`.
2. Defined on the `Product`, including a `Product` associated with a `Plan` or `Price` included in the invoice. If a `Subscription` contains multiple items, Stripe uses the first one in its [items.data](https://docs.stripe.com/api/subscriptions/object.md#subscription_object-items-data) array (not the `Invoice`’s `lines.data` array) that has a custom statement descriptor.
3. The default statement descriptor for the charge type.

## Set Japanese statement descriptors

We recommend setting the static components of kanji and kana statement descriptors for Japanese connected accounts. You can set all descriptors and their corresponding prefixes when creating a Japanese connected account:

#### With controller properties

```curl
curl https://api.stripe.com/v1/accounts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "controller[stripe_dashboard][type]=none" \
  -d "controller[fees][payer]=application" \
  -d "controller[losses][payments]=application" \
  -d "controller[requirement_collection]=application" \
  -d country=JP \
  -d business_type=company \
  -d "capabilities[card_payments][requested]=true" \
  -d "capabilities[transfers][requested]=true" \
  -d "settings[card_payments][statement_descriptor_prefix]=example prefix" \
  -d "settings[card_payments][statement_descriptor_prefix_kanji]=漢字プリフィックス" \
  -d "settings[card_payments][statement_descriptor_prefix_kana]=カナプリフィックス" \
  -d "settings[payments][statement_descriptor]=example descriptor" \
  -d "settings[payments][statement_descriptor_kanji]=漢字明細" \
  -d "settings[payments][statement_descriptor_kana]=カナメイサイ"
```

#### With account type

```curl
curl https://api.stripe.com/v1/accounts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d type=custom \
  -d country=JP \
  -d business_type=company \
  -d "capabilities[card_payments][requested]=true" \
  -d "capabilities[transfers][requested]=true" \
  -d "settings[card_payments][statement_descriptor_prefix]=example prefix" \
  -d "settings[card_payments][statement_descriptor_prefix_kanji]=漢字プリフィックス" \
  -d "settings[card_payments][statement_descriptor_prefix_kana]=カナプリフィックス" \
  -d "settings[payments][statement_descriptor]=example descriptor" \
  -d "settings[payments][statement_descriptor_kanji]=漢字明細" \
  -d "settings[payments][statement_descriptor_kana]=カナメイサイ"
```

You can set dynamic kanji and kana suffixes when creating card charges with [payment_method_options[card][statement_descriptor_suffix_kanji]](https://docs.stripe.com/api/payment_intents/create.md?api-version=preview#create_payment_intent-payment_method_options-card-statement_descriptor_suffix_kanji) and [payment_method_options[card][statement_descriptor_suffix_kana]](https://docs.stripe.com/api/payment_intents/create.md?api-version=preview#create_payment_intent-payment_method_options-card-statement_descriptor_suffix_kana).

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=1000 \
  -d currency=jpy \
  -d "automatic_payment_methods[enabled]=true" \
  -d "statement_descriptor_suffix=example descriptor" \
  -d "payment_method_options[card][statement_descriptor_suffix_kanji]=漢字サフィックス" \
  -d "payment_method_options[card][statement_descriptor_suffix_kana]=カナサフィックス"
```

See [Japanese statement descriptors](https://docs.stripe.com/get-started/account/statement-descriptors.md#set-japanese-statement-descriptors) for more details.
