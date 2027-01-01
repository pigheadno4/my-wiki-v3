<!-- Source URL: https://docs.stripe.com/treasury/connect/legacy/v1/using-v2-with-v1 -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Use v2 APIs with Financial Accounts v1

Learn about integrating v2 APIs with Treasury for platforms.

> #### Legacy integration
> 
> The v1 version of Treasury for platforms is a legacy integration that doesn’t support many of the features introduced in [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md). Don’t build a new v1 integration.

Financial Accounts v1 integrations are compatible with Money Management v2 APIs. You can continue onboarding your connected accounts and financial accounts using API v1 and integrate with certain v2 APIs.

As of [2026-12-16.preview](https://docs.stripe.com/changelog.md), the following v2 features are available on Financial Accounts v1 for platforms:

- Creating v2 OutboundPayments (including sending money to international destinations in more than 100 destination currencies)
- Onboarding Recipients of your v2 OutboundPayments as v2 Account objects
- Creating v2 PayoutMethods for those Recipients
- Creating USD financial addresses with v2 APIs (if Stripe has enabled access for your platform)

You can integrate key features that are only available on v2 APIs while keeping existing traffic on your v1 integration. For example, if you currently use v1 APIs, your platform can route all international OutboundPayments to v2, while keeping domestic payouts on v1.

This guide helps you get started with the fundamentals of the interoperability between FinancialAccounts v1 and v2 APIs.

## Financial Accounts

Your v1 Financial Account ID is usable in the v2 APIs, without further translation. When a request provides the v1 Financial Account ID, Stripe reads from and writes to the v1 Financial Account balance.

If you add money to your v1 FinancialAccount with a v1 InboundTransfer or v1 ReceivedCredit, those funds become available to use with OutboundPayments v2.

Funds that are reserved or spent by a v2 OutboundPayment reflect immediately when your integration reads against the v1 Financial Account.

### Create a USD financial address

Creating USD Financial Addresses with v2 APIs requires separate access. Contact your Stripe representative to confirm that Stripe has enabled this capability for your platform.

After you receive access, pass your existing v1 Treasury Financial Account ID to the v2 Financial Addresses create operation. Stripe creates a separate set of bank details for receiving USD, not another Financial Account.

Funds received at the new Financial Address enter the same Financial Account. The new Financial Address doesn’t replace your existing v1 ABA routing and account details.

To create a Financial Address and retrieve its bank details, see the [v2 Financial Address guide](https://docs.stripe.com/treasury/connect/moving-money/fund-a-financial-account.md#external-account).

## Transactions

The v2 OutboundPayment transactions still appear in your Transactions API v1. Existing systems can continue ingesting v1 Transactions, even if your integration has a mixture of money movement objects in v1 and v2.

Inspect the `flow_type` enum on a Transaction to determine if it’s created for the v1 API or v2 API. All v2 types are prefixed with `money_management_`. A v2 OutboundPayment can’t be loaded in the OutboundPayment API v1, or vice versa.

```curl
curl https://api.stripe.com/v1/treasury/transactions/{{TRANSACTION_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}"
```

```json
{
  "object": "list",
  "url": "/v1/treasury/transactions",
  "has_more": false,
  "data": [
    {
      "id": "{{TRANSACTION_ID}}",
      "object": "treasury.transaction",
      "amount": -2233,
      "balance_impact": {
        "cash": -2233,
        "inbound_pending": 0,
        "outbound_pending": 0
      },
      "created": 1680755802,
      "currency": "usd",
      "description": "Acme LLC | Outbound Payment | international payment",
      "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
      "flow": "{{OUTBOUND_PAYMENT_ID}}",
      "flow_type": "money_management_outbound_payment", // signals flow must be loaded on V2
      "livemode": true,
      "status": "posted",
      "status_transitions": {
        "posted_at": 1680755802,
        "void_at": null
      }
    }
  ]
}
```

With this information, you can call the OutboundPayment v2 API to load the full resource.

```curl
curl https://api.stripe.com/v2/money_management/outbound_payments/{{OUTBOUND_PAYMENT_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

## Accounts

In Financial Accounts v1 integration, Accounts v1 objects represent Connected Accounts. Customer objects in v1 model the “recipient” of your OutboundPayments in v1.

In v2 APIs, these entities are all represented as Account v2 objects. When using OutboundPayments v2, Connected Accounts are still represented by Accounts, and the Customer v1 objects are also represented as Accounts with `recipient` configurations. To enable these different roles, your platform must apply the correct configurations on the Accounts v2 object.

For [Recipients](https://docs.stripe.com/treasury/connect/legacy/v1/using-v2-with-v1/manage-external-recipients.md), you must apply the `recipient` configuration on the Accounts v2 object. This is the v2 representation of a Customers v1 object. For Connected Accounts that own Treasury accounts, you must apply the `money_manager` configuration on their Accounts v2 object.

## Existing connected accounts and financial accounts

Stripe automatically projects your existing Connected Accounts and Treasury accounts to become compatible with v2 APIs. No action is required from you.

If you continuously expect to onboard new Connected Accounts and provision new Treasury accounts (even for existing Connected Accounts), you must update your integration by following the [Projection](https://docs.stripe.com/treasury/connect/legacy/v1/using-v2-with-v1.md#projection) section below.

If you want to test v2 APIs on sandbox or live mode accounts with a fixed set of objects, you can skip this step.

## Projection

“Projection” is the process of making an object in one API version (v1 or v2) usable with the other version (v1 or v2). Projection is an asynchronous process. If your integration attempts to immediately use a projected ID in the v2 APIs, you might receive error messages.

This section provides details about projection expectations and guidelines for writing a robust integration to handle new objects that are expected to be projected.

### Financial Account projection

Although you can create v1 Financial Accounts without fully activating the `treasury` capability on the v1 Connected Account, the v1 Financial Account features don’t transition to `active` until the `treasury` capability is activated. The v1 Financial Account projection doesn’t happen until the `treasury` capability is active.

When the `treasury` capability is active, the v1 Financial Account is projected asynchronously for usage with the v2 APIs. On completion, your integration receives a [v2.money_management.financial_account.updated](https://docs.stripe.com/api/v2/money-management/financial-accounts/event-types.md?api-version=preview#v2_financial_accounts_event_types-v2.money_management.financial_account.updated) event. Receiving this event indicates the v1 Financial Account is projected successfully.

When a v1 Financial Account is projected, Stripe automatically applies the `money_manager` configuration on that Connected Account’s v2 Account. Stripe also requests the `business_storage.inbound.usd` and `business_storage.outbound.usd` money manager capabilities, which are required for all v2 Accounts that provision a v2 Financial Account.

The `business_storage.inbound.usd` and `business_storage.outbound.usd` money manager capabilities synchronize with your connected account’s `treasury` capability. If the `treasury` capability is unrequested or becomes restricted, the same limitations propagate to the v2 APIs.

### Transaction projection

When a v2 OutboundPayment is created, the corresponding v2 Transaction is generated asynchronously. Unlike the v1 APIs, a v2 Transaction isn’t persisted synchronously in the same API request. Because v1 Transactions don’t have a creation webhook, you must listen for the v2 Transaction [v2.money_management.transaction.created](https://docs.stripe.com/api/v2/money-management/transactions/event-types.md?api-version=preview#v2_transactions_event_types-v2.money_management.transaction.created) webhook instead.

You can’t use v2 Transaction IDs in the Transactions v1 API. To locate the corresponding v1 Transaction ID, make an additional v2 Event request to inspect the full event’s payload.

```curl
curl https://api.stripe.com/v2/core/events/{{EVENT_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}"
```

```json
{
  "id": "{{EVENT_ID}}",
  "object": "v2.core.event",
  "context": null,
  "created": "2025-10-11T01:19:43.976Z",
  "data": {
    "treasury_transaction": "{{V1_TRANSACTION_ID}}"
  },
  "reason": null,
  "related_object": {
    "id": "{{V2_TRANSACTION_ID}}",
    "type": "v2.money_management.transaction",
    "url": "/v2/money_management/transactions/{{V2_TRANSACTION_ID}}"
  },
  "type": "v2.money_management.transaction.created",
  "livemode": false
}
```

In the `data.treasury_transaction` field, you can find the correct ID to fetch the backwards projected Transaction in the V1 APIs. If your integration doesn’t require tailing Transactions writes, this section is optional and you can continue listing or exporting Transactions as usual.

### Account projection

Accounts in v1 are automatically projected to Accounts in v2, which is also an asynchronous process. Because of how Financial Account projection works, your integration should listen for the `v2.money_management.financial_account.updated` event before requesting any subsequent money manager capabilities (such as the OutboundPayments capability) on the Account in v2.

The Financial Account projection workflow applies the initial updates to `money_manager`’s `business_storage.inbound.usd` and `business_storage.outbound.usd` capabilities on your behalf. Waiting for the workflow to complete guarantees that the Account in v2 is already projected.

To interact with the v2 Account before projecting a v1 Financial Account, you can subscribe to the v2 Account’s `v2.core.account.created` event as a workaround.

## Manage projected FinancialAccounts

A key difference between the v1 and v2 APIs is that Financial Account features have moved to the `money_manager` configuration on the v2 Account.

Outside of the `treasury` capability’s interaction with `business_storage.inbound.usd` and `business_storage.outbound.usd`, the other money manager capabilities have no direct relationship with their similarly named Financial Account v1 feature counterparts.

For example, the v1 FinancialAccount’s `outbound_payments` feature must be managed and requested independently of the v2 Account’s `money_manager.outbound_payments.*` capabilities. Requesting or unrequesting one of the above doesn’t affect the other, even if their names are similar.

The v1 FinancialAccount features continue to control access to the v1 APIs, whereas the v2 Account money manager capabilities only protect access to the Money Management v2 APIs. To disable all money movement for your connected account, you must unrequest all variants on both API versions.

To enable OutboundPayments v2 on an existing connected account, request the appropriate capability:

- To send payments to a bank account, set [configuration.money_manager.capabilities.outbound_payments.bank_accounts.requested](https://docs.stripe.com/api/v2/core/accounts/update.md?api-version=preview#v2_update_accounts-configuration-money_manager-capabilities-outbound_payments-bank_accounts-requested) to `true`.
- To send payments using a paper check, set `configuration.money_manager.capabilities.outbound_payments.paper_checks.requested` to `true`.

> #### Request access
> 
> Paper check payouts require separate access in addition to Treasury for platforms. If you already use Treasury for platforms, contact your Stripe representative to request this feature.

```curl
curl -X POST https://api.stripe.com/v2/core/accounts/{{CONNECTED_ACCOUNT_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "include": [
        "configuration.money_manager",
        "requirements"
    ],
    "configuration": {
        "money_manager": {
            "capabilities": {
                "outbound_payments": {
                    "bank_accounts": {
                        "requested": true
                    }
                }
            }
        }
    }
  }'
```

Using the Close FinancialAccount v1 endpoint affects access to the v2 APIs. If you have a closed v1 Financial Account, that v1 Financial Account ID can no longer be used to create a v2 OutboundPayment.

## Sandbox requirements 

To test the v2 API features, you must create a sandbox for your platform and connected account. Using test mode keys on your live accounts (or test mode connected accounts created with your test mode keys) isn’t supported.

Live mode isn’t subject to this restriction. All existing live mode Stripe Accounts (such as platforms and custom connected accounts) are functional with the v2 APIs.

## Next Steps

Next, learn how to use v2 APIs to create an [OutboundPayment](https://docs.stripe.com/treasury/connect/legacy/v1/using-v2-with-v1/outbound-payments.md) and [Recipient](https://docs.stripe.com/treasury/connect/legacy/v1/using-v2-with-v1/manage-external-recipients.md).
