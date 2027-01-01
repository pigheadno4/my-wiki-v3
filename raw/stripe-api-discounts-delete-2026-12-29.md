<!-- Source URL: https://docs.stripe.com/api/discounts/delete -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Delete a customer discount

Removes the currently applied discount on a customer.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createCustomer
POST /v1/customers {"name":"Jenny Rosen","email":"jennyrosen@example.com"}

## Request

```curl
curl -X DELETE https://api.stripe.com/v1/customers/{{CUSTOMER_ID}}/discount \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "object": "discount",
  "deleted": true
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

An object with a deleted flag set to true upon success. This call returns [an error](https://docs.stripe.com/api/errors.md) otherwise, such as if no discount exists on this customer.
