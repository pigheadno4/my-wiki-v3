<!-- Source URL: https://docs.metronome.com/api-reference/introduction.md -->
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

# API Reference

Metronome powers your billing to ensure accurate invoices and enable easy pricing changes as you grow.

Our APIs support idempotency, pagination, and customer fields to provide robust flexibility and reliability at any scale. To get started, read our [API Quickstart](https://docs.metronome.com/api-reference/api-quickstart.md), learn more about [How Metronome Works](https://docs.metronome.com/guides/get-started/how-metronome-works.md), or check out our SDKs:

> [card] [Python](https://github.com/Metronome-Industries/metronome-python/blob/main/README.md)

> [card] [Go](https://github.com/Metronome-Industries/metronome-go/blob/main/README.md)

> [card] [Ruby](https://github.com/Metronome-Industries/metronome-ruby/blob/main/README.md)

> [card] [Node.js](https://github.com/Metronome-Industries/metronome-node/blob/main/README.md)

> [card] [Java](https://github.com/Metronome-Industries/metronome-java/blob/main/README.md)

# Endpoints

> [card] [Usage](https://docs.metronome.com/api-reference/usage/ingest-events.md)
>
> Send usage events from your application.

> [card] [Billable Metrics](https://docs.metronome.com/api-reference/billable-metrics/create-a-billable-metric.md)
>
> Convert raw usage events into invoice quantities.

> [card] [Products](https://docs.metronome.com/api-reference/products/create-a-product.md)
>
> Define line items on an invoice.

> [card] [Rate cards](https://docs.metronome.com/api-reference/rate-cards/create-a-rate-card.md)
>
> Set your base prices.

> [card] [Customers](https://docs.metronome.com/api-reference/customers/create-a-customer.md)
>
> Represent your customer relationships.

> [card] [Contracts](https://docs.metronome.com/api-reference/contracts/create-a-contract.md)
>
> Define invoice behavior for a given customer.

> [card] [Packages](https://docs.metronome.com/api-reference/contracts/create-a-package.md)
>
> Reusable, time-relative sets of contract terms.

> [card] [Commits and Credits](https://docs.metronome.com/api-reference/credits-and-commits/create-a-commit.md)
>
> Modify invoice amounts.

> [card] [Invoices](https://docs.metronome.com/api-reference/invoices/get-an-invoice.md)
>
> A set of charges for a single billing cycle.

> [card] [Notifications](https://docs.metronome.com/api-reference/alerts/create-a-threshold-notification.md)
>
> Power workflows based on state from Metronome.
