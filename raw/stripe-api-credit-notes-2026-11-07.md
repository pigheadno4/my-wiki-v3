<!-- Source URL: https://docs.stripe.com/api/credit_notes -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Credit Notes

## Endpoints

### Create a credit note

- [POST /v1/credit_notes](https://docs.stripe.com/api/credit_notes/create.md)

### Update a credit note

- [POST /v1/credit_notes/:id](https://docs.stripe.com/api/credit_notes/update.md)

### Retrieve a credit note

- [GET /v1/credit_notes/:id](https://docs.stripe.com/api/credit_notes/retrieve.md)

### Retrieve a credit note preview's line items

- [GET /v1/credit_notes/preview/lines](https://docs.stripe.com/api/credit_notes/preview_lines.md)

### Retrieve a credit note's line items

- [GET /v1/credit_notes/:id/lines](https://docs.stripe.com/api/credit_notes/lines.md)

### List all credit notes

- [GET /v1/credit_notes](https://docs.stripe.com/api/credit_notes/list.md)

### Preview a credit note

- [GET /v1/credit_notes/preview](https://docs.stripe.com/api/credit_notes/preview.md)

### Void a credit note

- [POST /v1/credit_notes/:id/void](https://docs.stripe.com/api/credit_notes/void.md)

## Events

- `credit_note.created`
Occurs whenever a credit note is created.

- `credit_note.updated`
Occurs whenever a credit note is updated.

- `credit_note.voided`
Occurs whenever a credit note is voided.

Issue a credit note to adjust an invoice’s amount after the invoice is finalized.

Related guide: [Credit notes](https://docs.stripe.com/billing/invoices/credit-notes.md)
