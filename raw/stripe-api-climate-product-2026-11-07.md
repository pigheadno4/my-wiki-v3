<!-- Source URL: https://docs.stripe.com/api/climate/product -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Climate Products

## Endpoints

### Retrieve a product

- [GET /v1/climate/products/:id](https://docs.stripe.com/api/climate/product/retrieve.md)

### List products

- [GET /v1/climate/products](https://docs.stripe.com/api/climate/product/list.md)

## Events

- `climate.product.created`
Occurs when a Climate product is created.

- `climate.product.pricing_updated`
Occurs when a Climate product is updated.

A Climate product represents a type of carbon removal unit available for reservation. You can retrieve it to see the current price and availability.
