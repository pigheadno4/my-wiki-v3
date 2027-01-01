<!-- Source URL: https://docs.stripe.com/global-payouts/credential-reuse -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Reuse payment credentials for Global Payouts

Reuse a customer's payment method as a payout method for sending payouts.

If you’ve already collected identity and payment method information from a customer to accept payments, such as debit card or bank account details, you can reuse it to send payouts to that customer with [Global Payouts](https://docs.stripe.com/global-payouts.md). Your customer doesn’t need to submit their details again.

Potential use cases include:

- **Insurance**: Collect an insurance premium from a customer up front, and send payouts for approved claims later using the same payout method.
- **Referral programs**: Collect a sign-up fee or subscription payment from a member, and send referral bonus payouts later using the same payout method.

## Availability

Credential reuse for Global Payouts is available to eligible integrations that [represent customers using the Accounts v2 API](https://docs.stripe.com/accounts-v2/use-accounts-as-customers.md). If you use the Customers API, you must first [migrate to use the Accounts v2 API](https://docs.stripe.com/global-payouts/credential-reuse.md#migrate-to-accounts-v2).

Stripe accounts based in India aren’t supported. This restriction applies to your Stripe account’s country, not your customer’s location, the recipient’s country, or the card’s issuing country. For example, a US-based integration can reuse credentials for a customer `Account` in India, but an India-based integration can’t reuse credentials for any customer `Account`.

Use the latest preview API version compatible with your integration. The earliest supported version of credential reuse is `2026-04-22.preview`.

## Supported payment method types

You can reuse credentials from *PaymentMethods* (PaymentMethods represent your customer's payment instruments, used with the Payment Intents or Setup Intents APIs) for the following payment method types:

- US, EU, and UK debit cards
- US bank accounts (ACH direct debit)

As Stripe adds support for more payment method types for credential reuse, eligible credentials of those types automatically appear in [list PayoutMethods](https://docs.stripe.com/api/v2/money-management/payout-methods/list.md?api-version=preview) responses. If your integration supports only certain payout method types, filter the results to include only those types. You must still [enable the payout method](https://docs.stripe.com/global-payouts/credential-reuse.md#enable-the-payoutmethod) before you use it for payouts.

You can’t reuse credentials from cards added through a digital wallet, such as Apple Pay or Google Pay, or from legacy [Cards](https://docs.stripe.com/api/cards.md) or [Sources](https://docs.stripe.com/api/sources.md).

If you [share customers and payment methods across accounts in your organization](https://docs.stripe.com/get-started/account/orgs/sharing/customers-payment-methods.md), you can only reuse payment method credentials in the account that collected them. You can’t use them to create a payout method for a different account in the sharing group.

## Use API keys

Sandbox secret keys work with the Global Payouts APIs, but full-access keys don’t work in live mode. For live requests, use a secret key with limited permissions. To get started, [create a secret key](https://dashboard.stripe.com/apikeys/create) and in **Start with a template**, under **Money movement**, select **Send payouts to recipients**.

The key needs these permissions. If you build a custom key, or the template doesn’t include one of them, add it before you create the key:

- `Recipient Configuration: Write`
- `Merchant Configuration: Write`
- `Money Management Financial Accounts: Read`
- `Money Management Payout Methods: Write`
- `Money Management Outbound Payments: Write`
- `Money Management Payout Intents: Write`

## How credential reuse works

When credential reuse is enabled, adding a `PaymentMethod` to an eligible `Account` automatically adds an associated `PayoutMethod`. However, you must enable the `PayoutMethod` before you can use it.

Any updates to the `PaymentMethod` that are relevant to the `PayoutMethod`, such as the card expiration date, automatically propagate to the `PayoutMethod`. You can’t update a `PayoutMethod` directly.

## Prepare your integration

Before you collect payment credentials, enable the payment method types you want to support and configure event destinations for `PayoutMethod` events.

### Enable payment method types

Go to the [Payment methods](https://dashboard.stripe.com/settings/payment_methods) page in your Dashboard and enable the payment method types that you want to support:

- **Cards** for US, EU, and UK debit cards
- **ACH Direct Debit** for US bank accounts

### Set up PayoutMethod notifications

Stripe creates the `PayoutMethod` asynchronously. To be notified when a `PayoutMethod` is created, [set up an event destination](https://docs.stripe.com/events/set-up-events.md) to listen for the [v2.money_management.payout_method.created](https://docs.stripe.com/api/v2/money-management/payout-methods/event-types.md?api-version=preview#v2_payout_methods_event_types-v2.money_management.payout_method.created) event.

To be notified when a `PaymentMethod` update propagates to the associated `PayoutMethod`, set up an event destination to listen for the [v2.money_management.payout_method.updated](https://docs.stripe.com/api/v2/money-management/payout-methods/event-types.md?api-version=preview#v2_payout_methods_event_types-v2.money_management.payout_method.updated) event.

When you receive webhook events, make sure to [verify the event signatures](https://docs.stripe.com/webhooks.md#verify-events) and use [Stripe’s public IP address list](https://docs.stripe.com/ips.md).

## Create the customer Account

This workflow assumes that you’re directly creating `Account` objects using the Accounts v2 API.

To represent a customer and store payment methods, an `Account` must have the `customer` configuration. To receive payouts using Global Payouts, an `Account` must have the `recipient` configuration and at least one active [payout capability](https://docs.stripe.com/global-payouts/recipient-creation.md?dashboard-or-api=api#capabilities).

You can add configurations and request capabilities when you create an `Account`, or [update](https://docs.stripe.com/api/v2/core/accounts/update.md) it later. For example, you can enable Global Payouts for an existing customer `Account` by updating it to add the `recipient` configuration and request a payout capability.

This example creates a customer `Account` that can receive payouts to a bank account:

```curl
curl -X POST https://api.stripe.com/v2/core/accounts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "contact_email": "jenny.rosen@example.com",
    "display_name": "Jenny Rosen",
    "identity": {
        "country": "us",
        "entity_type": "individual",
        "individual": {
            "address": {
                "city": "San Francisco",
                "line1": "123 Main St",
                "postal_code": "94105",
                "state": "CA",
                "country": "US"
            },
            "given_name": "Jenny",
            "surname": "Rosen"
        }
    },
    "configuration": {
        "customer": {},
        "recipient": {
            "capabilities": {
                "bank_accounts": {
                    "local": {
                        "requested": true
                    }
                }
            }
        }
    },
    "include": [
        "configuration.customer",
        "configuration.recipient",
        "identity"
    ]
  }'
```

## Collect payment credentials and create the PaymentMethod

You can use [any payment flow](https://docs.stripe.com/payments/use-cases/get-started.md) to collect payment method information, as long as it attaches a supported `PaymentMethod` to a v2 `Account` representing the customer. You don’t have to create a payment.

In most cases, Stripe recommends that you use [dynamic payment methods](https://docs.stripe.com/payments/payment-methods/dynamic-payment-methods.md), which lets Stripe decide which payment methods to present to a given customer. To restrict the presented options to payment method types that support credential reuse, you can create a [payment method configuration](https://docs.stripe.com/payments/payment-method-configurations.md).

For specific instructions, see the docs on collecting and saving [cards](https://docs.stripe.com/payments/cards/save-and-reuse.md?credential-management=stripe-managed&intent-type=save-without-charging) and [US bank accounts (ACH)](https://docs.stripe.com/payments/ach-direct-debit/set-up-payment.md?payment-ui=elements). In examples that use a `customer` parameter to provide a `Customer` ID, instead provide the ID of the v2 `Account` in the `customer_account` parameter.

## Retrieve and enable the PayoutMethod

Stripe automatically projects an eligible `PaymentMethod` to a `PayoutMethod`. The prefix of the `PayoutMethod` ID depends on the credential type (for example, `usba_` or `card_`). Because Stripe creates the `PayoutMethod` asynchronously, listen for the creation event to get the `PayoutMethod` ID. You can also search for it using the Payout Methods API.

### Retrieve the PayoutMethod

#### Listen for the event

Use the [webhook](https://docs.stripe.com/webhooks.md) that you set up to listen for the `v2.money_management.payout_method.created` event. The event notification includes the `PayoutMethod` ID in its [related_object.id](https://docs.stripe.com/api/v2/core/events/event-types.md#v2_event_types-v2.money_management.payout_method.created-related_object-id) property:

```json
{
  "id": "{{EVENT_ID}}",
  "object": "v2.core.event",
  "type": "v2.money_management.payout_method.created",
  "created": "2026-04-29T12:00:00+0000",
  "related_object": {
    "id": "{{PAYOUT_METHOD_ID}}", // The new PayoutMethod ID
    "type": "v2.money_management.payout_method",
    "url": "/v2/money_management/payout_methods/{{PAYOUT_METHOD_ID}}"
  },
  "changes": null,
  "context": null,
  "data": {},
  "reason": null,
  "livemode": false
}
```

#### Search for the PayoutMethod

Search for the projected `PayoutMethod` by calling [list PayoutMethods](https://docs.stripe.com/api/v2/money-management/payout-methods/list.md?api-version=preview) and setting the `Stripe-Context` header to the customer `Account` ID. For example:

```curl
curl https://api.stripe.com/v2/money_management/payout_methods \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}"
```

Search the results for the entry whose [alternative_reference.id](https://docs.stripe.com/api/v2/money-management/payout-methods/list.md?api-version=preview#v2_list_payout_methods-response-data-alternative_reference-id) property matches the ID of the `PaymentMethod`. That entry’s [id](https://docs.stripe.com/api/v2/money-management/payout-methods/list.md?api-version=preview#v2_list_payout_methods-response-data-id) property contains the new `PayoutMethod` ID:

```json
{
  "data": [
    {
      "id": "{{PAYOUT_METHOD_ID}}", // The new PayoutMethod ID
      "object": "v2.money_management.payout_method",
      "alternative_reference": {
        "id": "{{PAYMENT_METHOD_ID}}", // The ID of the associated PaymentMethod
        "type": "payment_method"
      },
      "archived": false,
      "available_payout_speeds": [
        "instant",
        "standard"
      ],
      "bank_account": {
        "bank_account_type": "checking",
        "bank_name": "STRIPE TEST BANK",
        "branch_number": null,
        "country": "US",
        "enabled_delivery_schemes": [
          "local"
        ],
        "financial_connections_account": null,
        "last4": "6789",
        "routing_number": "110000000",
        "supported_currencies": [
          "usd"
        ],
        "swift_code": null
      },
      "created": "2026-04-29T12:00:00+0000",
      "latest_outbound_setup_intent": null,
      "restricted": false,
      "type": "bank_account",
      "usage_status": {
        "payments": "disabled",
        "transfers": "disabled"
      },
      "livemode": false
    }
  ]
}
```

### Enable the PayoutMethod

By default, both payments and transfers are disabled. You can’t use the `PayoutMethod` until you enable them.

```json
{
  "id": "{{PAYOUT_METHOD_ID}}",
  "object": "v2.money_management.payout_method",
  "alternative_reference": {
    "id": "{{PAYMENT_METHOD_ID}}",
    "type": "payment_method"
  },
  "usage_status": {
    "payments": "disabled",
    "transfers": "disabled"
  }
}
```

To enable the `PayoutMethod`, [create an OutboundSetupIntent](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/create.md?api-version=preview). Set the `Stripe-Context` header to the customer `Account` ID and pass the `PayoutMethod` ID in the `payout_method` parameter. For example:

```curl
curl -X POST https://api.stripe.com/v2/money_management/outbound_setup_intents \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  --json '{
    "payout_method": "{{PAYOUT_METHOD_ID}}",
    "usage_intent": "payment"
  }'
```

The response contains the updated `PayoutMethod` in its [payout_method](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/object.md?api-version=preview#v2_outbound_setup_intent_object-payout_method) property:

```json
{
  "id": "{{OUTBOUND_SETUP_INTENT_ID}}",
  "object": "v2.money_management.outbound_setup_intent",
  "next_action": null,
  "payout_method": {
    "id": "{{PAYOUT_METHOD_ID}}",
    "object": "v2.money_management.payout_method",
    "usage_status": {
      "payments": "eligible",
      "transfers": "eligible"
    }
  },
  "status": "succeeded",
  "usage_intent": "payment"
}
```

Optionally, you can make the `PayoutMethod` the customer `Account`’s [default PayoutMethod for the associated currency](https://docs.stripe.com/global-payouts/recipient-creation.md?dashboard-or-api=api#set-a-default-payout-method-for-a-recipient).

## Send a payout to the recipient customer

Before you send a payout, [confirm that the Global Payouts recipient capability you requested is active](https://docs.stripe.com/global-payouts/recipient-creation.md?dashboard-or-api=api#confirm-recipient-is-enabled). You can’t send a payout to the `Account` unless the capability’s `status` is `active`.

If the capability is active, [send the payout](https://docs.stripe.com/global-payouts/send-money.md) normally.

## Manage credential updates

When a `PaymentMethod` update applies to the associated `PayoutMethod` (for example, [detaching a payment method from a customer](https://docs.stripe.com/api/payment_methods/detach.md) or [updating a card’s expiration date](https://docs.stripe.com/api/payment_methods/update.md#update_payment_method-card-exp_year)), it automatically propagates to the `PayoutMethod`. To be notified, use the [webhook](https://docs.stripe.com/webhooks.md) that you set up to listen for the `v2.money_management.payout_method.updated` event. When you receive a notification, identify the `PayoutMethod` using the notification’s [related_object.id](https://docs.stripe.com/api/v2/core/events/event-types.md#v2_event_types-v2.money_management.payout_method.updated-related_object-id) property, and use its [id](https://docs.stripe.com/api/v2/core/events/event-types.md#v2_event_types-v2.money_management.payout_method.updated-id) property to retrieve the full event. The changes appear in the full event’s [changes](https://docs.stripe.com/api/v2/core/events/event-types.md#v2_event_types-v2.money_management.payout_method.updated-changes) property.

Some updates affect both objects the same way. For example, changing a card’s expiration date updates the `card.exp_month` and `card.exp_year` properties on both objects.

Other updates affect the objects differently. For example, detaching the `PaymentMethod` from the `Account` updates the `PaymentMethod`’s `customer_account` property, but the `PayoutMethod` doesn’t have a `customer_account`. Instead, detaching the `PaymentMethod` changes the `PayoutMethod`’s [archived](https://docs.stripe.com/api/v2/money-management/payout-methods/object.md#v2_payout_method_object-archived) property from false to true.

The following example detaches a `PaymentMethod`:

```curl
curl -X POST https://api.stripe.com/v1/payment_methods/{{PAYMENT_METHOD_ID}}/detach \
  -u "<<YOUR_SECRET_KEY>>:"
```

The response shows that `customer_account` is now null:

```json
{
  "id": "{{PAYMENT_METHOD_ID}}",
  "object": "payment_method",
  "customer_account": null,
  "type": "us_bank_account"
  // other PaymentMethod properties
}
```

When the `v2.money_management.payout_method.updated` event notification arrives, retrieving the full event shows that `archived` has changed from false to true and the `usage_status` properties have changed from `eligible` to `ineligible`:

```json
{
  "id": "{{EVENT_ID}}",
  "object": "v2.core.event",
  "type": "v2.money_management.payout_method.updated",
  "created": "2026-04-30T12:00:00+0000",
  "related_object": {
    "id": "{{PAYOUT_METHOD_ID}}",
    "type": "v2.money_management.payout_method",
    "url": "/v2/money_management/payout_methods/{{PAYOUT_METHOD_ID}}"
  },
  "changes": {
    "before": {
      "archived": false,
      "usage_status": {
        "payments": "eligible",
        "transfers": "eligible"
      }
    },
    "after": {
      "archived": true,
      "usage_status": {
        "payments": "ineligible",
        "transfers": "ineligible"
      }
    }
  },
  "context": null,
  "data": {},
  "reason": null,
  "livemode": false
}
```

The updated `PayoutMethod` looks like this:

```json
{
  "id": "{{PAYOUT_METHOD_ID}}",
  "object": "v2.money_management.payout_method",
  "alternative_reference": {
    "id": "{{PAYMENT_METHOD_ID}}",
    "type": "payment_method"
  },
  "archived": true,
  "bank_account": {
    "bank_account_type": "checking",
    "bank_name": "STRIPE TEST BANK",
    "branch_number": null,
    "country": "US",
    "enabled_delivery_schemes": [
      "local"
    ],
    "financial_connections_account": null,
    "last4": "6789",
    "routing_number": "110000000",
    "supported_currencies": [
      "usd"
    ],
    "swift_code": null
  },
  "created": "2026-04-29T12:00:00+0000",
  "latest_outbound_setup_intent": null,
  "type": "bank_account",
  "usage_status": {
    "payments": "ineligible",
    "transfers": "ineligible"
  },
  "livemode": false
}
```

## Migrate from the Customers API to the Accounts v2 API 

Credential reuse for Global Payouts requires that you use customer-configured v2 `Account` objects instead of `Customer` objects. Unlike a `Customer`, which only supports payments, a v2 `Account` supports both payments and payouts. Before setting up credential reuse, [update your integration to use the Accounts v2 preview](https://docs.stripe.com/accounts-v2/use-accounts-as-customers.md).

If you enable **Reusable payment methods for Global Payouts** in your [Dashboard](https://dashboard.stripe.com/settings/previews), Stripe automatically enables the Accounts v2 preview and projects your existing `Customer` objects (ID prefix `cus_`) to v2 `Account` objects (ID prefix `acct_`). You can find each projected `Account`’s ID in the associated `Customer`’s [customer_account](https://docs.stripe.com/api/customers/object.md#customer_object-customer_account) property:

```json
{
  "id": "{{CUSTOMER_ID}}",
  "object": "customer",
  "customer_account": "{{CUSTOMER_ACCOUNT_ID}}",
  // other customer properties
}
```

When you create a v2 `Account` with the customer *configuration* (Account configurations represent role-based functionality that you can enable for accounts, such as merchant, customer, or recipient), Stripe automatically creates an associated `Customer` object (and stores the `Account` ID in its `customer_account`).

Because the preview maintains both objects for each customer, when you migrate your integration from the Customers API to the Accounts v2 API, you don’t have to update everything at the same time. Updating a v2 `Account` also updates the associated `Customer`, and vice versa, so your code can reference either object.

We recommend that you create `Account` objects directly. If you create a `Customer`, listen for the [v2.core.account.created](https://docs.stripe.com/api/v2/core/events/event-types.md#v2_event_types-v2.core.account.created) webhook event. An event with a `related_object.id` that matches the [customer_account](https://docs.stripe.com/api/customers/object.md#customer_object-customer_account) property of the `Customer` object indicates that the related `Account` object has been created.
