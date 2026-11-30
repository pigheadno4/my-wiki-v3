<!-- Source URL: https://docs.stripe.com/api/climate/order -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Climate Orders

## Endpoints

### Create an order

- [POST /v1/climate/orders](https://docs.stripe.com/api/climate/order/create.md)

### Update an order

- [POST /v1/climate/orders/:id](https://docs.stripe.com/api/climate/order/update.md)

### Retrieve an order

- [GET /v1/climate/orders/:id](https://docs.stripe.com/api/climate/order/retrieve.md)

### List orders

- [GET /v1/climate/orders](https://docs.stripe.com/api/climate/order/list.md)

### Cancel an order

- [POST /v1/climate/orders/:id/cancel](https://docs.stripe.com/api/climate/order/cancel.md)

## Events

- `climate.order.canceled`
Occurs when a Climate order is canceled.

- `climate.order.created`
Occurs when a Climate order is created.

- `climate.order.delayed`
Occurs when a Climate order is delayed.

- `climate.order.delivered`
Occurs when a Climate order is delivered.

- `climate.order.product_substituted`
Occurs when a Climate order’s product is substituted for another.

Orders represent your intent to purchase a particular Climate product. When you create an order, the payment is deducted from your merchant balance.
