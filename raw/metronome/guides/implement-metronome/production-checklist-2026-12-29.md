<!-- Source URL: https://docs.metronome.com/guides/implement-metronome/production-checklist.md -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: llms.txt,sitemap.xml -->

---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://docs.metronome.com/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://docs.metronome.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Metronome go-live checklist

A go-live readiness checklist to validate your Metronome billing integration before launching in production.## Validate usage and meteringInvoice accuracy starts with usage ingestion. Verifying and matching required [usage event](https://docs.metronome.com/guides/events/design-usage-events.md) fields to active [billable metrics](https://docs.metronome.com/guides/get-started/core-concepts/create-billable-metrics.md) ensures customers are charged what they used.Verify and check that:
            
            \<ul>* all required event [fields](https://docs.metronome.com/api-reference/usage/ingest-events.md) are present:
  \* `transaction_id`
  \* `customer_id` (or alias)
  \* `timestamp`
  \* `event_type`
  \* `properties`
    Follow a maximalist approach for properties: send as much metadata as possible, even if not pricing-relevant today, to future-proof your integration.
\* [idempotency](https://docs.metronome.com/api-reference/idempotency.md) is enabled for ingest events via [`transaction_id`](https://docs.metronome.com/guides/get-started/core-concepts/send-usage-events#heartbeat-event-idempotence%E2%80%8B). Visit the docs [here](https://docs.metronome.com/guides/get-started/core-concepts/send-usage-events.md#heartbeat-event-idempotence%E2%80%8B) for guidance on choosing a good `transaction_id`.
\* billable metrics are active and correctly match events by sampling Metronome’s [searchEvents](https://docs.metronome.com/api-reference/usage/search-events.md) endpoint.
\* usage events are queued through a reliable message queue (e.g., SQS, RabbitMQ) and that backdated usage up to 14 days is correctly ingested.
\* the ingestion pipeline is load tested to handle expected peak throughput.
\* fault injection tests are performed by simulating ingestion failures. Coordinate with  Metronome if you need help setting this up.</ul>
        ***## Confirm pricing and product setupPricing accuracy is critical. Double-check that [rate cards](https://docs.metronome.com/guides/get-started/core-concepts/create-manage-rate-cards.md) and overrides in production reflect your intended setup so invoices remain consistent and predictable.Verify and check that:
            
            \<ul>* the correct [products](https://docs.metronome.com/guides/get-started/core-concepts/create-products-contracts.md) (usage, composite, subscription, fixed) are being used; and configure tags, conversions, and group keys.
\* usage products are mapped to the intended billable metric.
\* the rate card is correct (currency, products, tiers/changes).</ul>
        ***## Provision customers and contracts[Customers](https://docs.metronome.com/guides/get-started/core-concepts/provision-customer.md) must exist in Metronome and be linked to [contracts](https://docs.metronome.com/guides/get-started/core-concepts/provision-contract.md) for billing to start. This mapping ensures all usage is attributed to the right account with the right pricing.Verify and check that:
            
            \<ul>* customers are created and, optionally, the ingest aliases are mapped correctly.
\* contracts are provisioned against the correct rate card and billing frequency.</ul>
        ***## Verify invoicing and payment flowsCustomers expect smooth, accurate billing. Confirm [invoices](https://docs.metronome.com/guides/get-started/core-concepts/how-invoicing-works.md) and payments are flowing correctly before launch.Verify and check that:
            
            \<ul>* that the invoice lifecycle is understood by your teams (draft → grace period → finalized).
\* that the `invoice.finalized` webhook is enabled and tested.
\* the delivery path is confirmed for your chosen [integration](https://metronome.com/integrations).</ul>
        ## Secure production environmentBefore launch, ensure that you’re running against production credentials, not sandbox. Using the correct [API tokens](https://docs.metronome.com/api-reference/authorization.md) gives you the foundation for secure, auditable billing that finance can reconcile and trust.Verify and check that:
            
            \<ul>* the production API token is created and stored securely.
\* if you [authenticate with a Stripe secret key](https://docs.metronome.com/api-reference/authentication.md#authenticate-with-a-stripe-secret-key), you've gone live in the Metronome app in the Stripe Dashboard and switched to your live secret key (`sk_live_...`).
\* IP [allowlisting](https://docs.metronome.com/guides/platform-configuration/allowlist.md) is enabled, if required.
\* all API endpoints point to production URLs (`https://api.metronome.com`)</ul>
        ***## Configure webhooks and API error handlingBilling is only reliable if your system knows when things go wrong or statuses change. [Webhooks](https://docs.metronome.com/guides/platform-configuration/webhooks/webhook-types.md) keep your systems in sync (invoice finalization, alert triggers), and retry/backoff/error-handling on API calls ensures no usage or revenue is lost.Verify and check that:
            
            \<ul>* the webhook endpoint is online and secured with signature verification using your Metronome webhook secret.
\* webhook processing is idempotent (safe on duplicate deliveries).
\* your retry/backoff policy is functional: retry with exponential backoff on 429/5xx status or network errors (the Metronome SDK has this retry/backoff behavior by default).
\* you have error handling for 4xx responses or errors raised by the Metronome SDK: DLQ + alert on these.</ul>
        ***## Set up monitoringYou can’t improve what you can’t see. Alerts keep you ahead of customer balance issues.Verify and check that:
            
            \<ul>* spend, credit, and commit alerts are configured.
\* webhook notifications are firing for alerts in a timely manner.
\* monitoring is in place on webhook delivery and ingest error rates.</ul>
        ***## Configure data exportData Export provides an auditable record of invoices, usage, and customer data outside Metronome. Enabling it ensures finance and RevOps can reconcile billing independently.Verify and check that:
            
            \<ul>* Data Export is enabled for your production environment.
\* the export destination (e.g., warehouse, S3) is configured and receiving data.
\* sample exports contain the expected objects (invoices, customers, usage).
\* reconciliation processes are defined so finance can validate invoice data against exported usage.</ul>
        ***## Run final end-to-end testFinally, simulate one end-to-end cycle in production. This gives confidence that invoices, totals, and payments line up in the real environment, to avoid exposing customers to errors.
            
            \<ul>* Verify and check that sandbox-to-production migration is complete.
\* Run a production dry run with a test customer: send events → confirm invoice totals → verify webhook → confirm successful payment processing.
\* Document rollback procedures in case of critical issues.</ul>
        
