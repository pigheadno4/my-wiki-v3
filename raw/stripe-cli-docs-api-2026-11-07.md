<!-- Source URL: https://docs.stripe.com/cli/docs/api -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## docs api

Look up Stripe API reference documentation by resource name, HTTP method
and path, or event type.

**Command:** `stripe docs api`

### Arguments

- `<method|resource|event>`
  Identifier used to look up an API reference page.
    - `resource`
      Resource name (for example, `product` or `customer`).
    - `<method> <path>`
      HTTP method and path (for example, `GET /v1/products` or `POST /v1/products/{id}`).
    - `<event>`
      Event type (for example, `charge.succeeded` or `payment_intent.created`).

### Examples

**Look up a resource**

```sh
stripe docs api product
```

**Look up by HTTP method and path**

```sh
stripe docs api GET /v1/products
```

**Look up an event type**

```sh
stripe docs api charge.succeeded
```
