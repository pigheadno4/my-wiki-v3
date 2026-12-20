<!-- Source URL: https://docs.stripe.com/api/quotes -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Quotes

## Endpoints

### Create a quote

- [POST /v1/quotes](https://docs.stripe.com/api/quotes/create.md)

### Update a quote

- [POST /v1/quotes/:id](https://docs.stripe.com/api/quotes/update.md)

### Retrieve a quote

- [GET /v1/quotes/:id](https://docs.stripe.com/api/quotes/retrieve.md)

### Retrieve a quote's line items

- [GET /v1/quotes/:id/line_items](https://docs.stripe.com/api/quotes/line_items/list.md)

### Retrieve a quote's upfront line items

- [GET /v1/quotes/:id/computed_upfront_line_items](https://docs.stripe.com/api/quotes/line_items/upfront/list.md)

### List all quotes

- [GET /v1/quotes](https://docs.stripe.com/api/quotes/list.md)

### Accept a quote

- [POST /v1/quotes/:id/accept](https://docs.stripe.com/api/quotes/accept.md)

### Cancel a quote

- [POST /v1/quotes/:id/cancel](https://docs.stripe.com/api/quotes/cancel.md)

### Download quote PDF

- [GET /v1/quotes/:id/pdf](https://docs.stripe.com/api/quotes/pdf.md)

### Finalize a quote

- [POST /v1/quotes/:id/finalize](https://docs.stripe.com/api/quotes/finalize.md)

## Events

- `quote.accepted`
Occurs whenever a quote is accepted.

- `quote.canceled`
Occurs whenever a quote is canceled.

- `quote.created`
Occurs whenever a quote is created.

- `quote.finalized`
Occurs whenever a quote is finalized.

- `quote.will_expire`
Occurs X number of days before a quote is scheduled to expire—where X is determined by Automations

A Quote is a way to model prices that you’d like to provide to a customer. Once accepted, it will automatically create an invoice, subscription or subscription schedule.
