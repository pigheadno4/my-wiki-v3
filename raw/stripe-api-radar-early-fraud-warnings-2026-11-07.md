<!-- Source URL: https://docs.stripe.com/api/radar/early_fraud_warnings -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Early Fraud Warnings

## Endpoints

### Retrieve an early fraud warning

- [GET /v1/radar/early_fraud_warnings/:id](https://docs.stripe.com/api/radar/early_fraud_warnings/retrieve.md)

### List all early fraud warnings

- [GET /v1/radar/early_fraud_warnings](https://docs.stripe.com/api/radar/early_fraud_warnings/list.md)

## Events

- `radar.early_fraud_warning.created`
Occurs whenever an early fraud warning is created.

- `radar.early_fraud_warning.updated`
Occurs whenever an early fraud warning is updated.

An early fraud warning indicates that the card issuer has notified us that a charge may be fraudulent.

Related guide: [Early fraud warnings](https://docs.stripe.com/disputes/measuring.md#early-fraud-warnings)
