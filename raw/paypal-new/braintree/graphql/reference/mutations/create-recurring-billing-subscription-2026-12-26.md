<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/create-recurring-billing-subscription.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# createRecurringBillingSubscription

Mutation · GraphQL API

Creates a new recurring billing subscription.

## Authentication

- SERVER

## Input

- `input` (`CreateRecurringBillingSubscriptionInput!`) — required

## Returns [RecurringBillingSubscriptionPayload](/braintree/graphql/reference/types/recurring-billing-subscription-payload)

The response object returned after a subscription-related mutation.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `subscription` (`RecurringBillingSubscription`): The subscription that was created, updated, or modified.

## Examples

### Create recurring billing subscription

Top-level input fields for creating a subscription.

```graphql
mutation createRecurringBillingSubscription($input: CreateRecurringBillingSubscriptionInput!) {
  createRecurringBillingSubscription(input: $input) {
    clientMutationId
    subscription {
      __typename
      id
      legacyId
      payPalDescription
      status
      price
      balance
      billingDayOfMonth
      currentBillingCycle
      numberOfBillingCycles
      failureCount
      daysPastDue
      timeline {
        firstBillingDate
        nextBillingDate
        billingPeriodStartDate
        billingPeriodEndDate
        paidThroughDate
        createdAt
        updatedAt
      }
      nextBillingPeriodAmount
      trial {
        duration
        durationUnit
      }
      descriptor {
        companyName
        phoneNumber
        url
      }
      planId
      paymentMethodId
      merchantAccountId
      addOns {
        amount
        quantity
        currentBillingCycle
        numberOfBillingCycles
        addOnId
      }
      discounts {
        amount
        quantity
        currentBillingCycle
        numberOfBillingCycles
        discountId
      }
      transactionIds
      statusHistory {
        status
        balance
        price
        subscriptionSource
        timestamp
        planId
        currencyIsoCode
      }
    }
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
