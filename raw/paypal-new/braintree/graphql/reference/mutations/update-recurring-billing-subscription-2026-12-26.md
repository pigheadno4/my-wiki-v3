<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/update-recurring-billing-subscription.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# updateRecurringBillingSubscription

Mutation · GraphQL API

Updates an existing recurring billing subscription.

## Authentication

- SERVER

## Input

- `input` (`UpdateRecurringBillingSubscriptionInput!`) — required

## Returns [RecurringBillingSubscriptionPayload](/braintree/graphql/reference/types/recurring-billing-subscription-payload)

The response object returned after a subscription-related mutation.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `subscription` (`RecurringBillingSubscription`): The subscription that was created, updated, or modified.

## Examples

### Update recurring billing subscription

Top-level input fields for updating a subscription.

```graphql
mutation updateRecurringBillingSubscription($input: UpdateRecurringBillingSubscriptionInput!) {
  updateRecurringBillingSubscription(input: $input) {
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
