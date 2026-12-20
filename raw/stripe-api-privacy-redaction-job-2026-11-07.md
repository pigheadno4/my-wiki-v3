<!-- Source URL: https://docs.stripe.com/api/privacy/redaction-job -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Redaction Jobs

## Endpoints

### Create a redaction job

- [POST /v1/privacy/redaction_jobs](https://docs.stripe.com/api/privacy/redaction-job/create.md)

### Update a redaction job

- [POST /v1/privacy/redaction_jobs/:id](https://docs.stripe.com/api/privacy/redaction-job/update.md)

### Retrieve a redaction job

- [GET /v1/privacy/redaction_jobs/:id](https://docs.stripe.com/api/privacy/redaction-job/retrieve.md)

### List all redaction jobs

- [GET /v1/privacy/redaction_jobs](https://docs.stripe.com/api/privacy/redaction-job/list.md)

### Cancel a redaction job

- [POST /v1/privacy/redaction_jobs/:id/cancel](https://docs.stripe.com/api/privacy/redaction-job/cancel.md)

### Run a redaction job

- [POST /v1/privacy/redaction_jobs/:id/run](https://docs.stripe.com/api/privacy/redaction-job/run.md)

### Validate a redaction job

- [POST /v1/privacy/redaction_jobs/:id/validate](https://docs.stripe.com/api/privacy/redaction-job/validate.md)

The Redaction Job object redacts Stripe objects. You can use it to coordinate the removal of personal information from selected objects, making them permanently inaccessible in the Stripe Dashboard and API.
