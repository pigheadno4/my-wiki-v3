<!-- Source URL: https://docs.metronome.com/api-reference/named-schedules/get-a-contracts-named-schedule.md -->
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

# Get a contract's named schedule

> Get a named schedule for the given contract. This endpoint's availability is dependent on your client's configuration.



## OpenAPI

````yaml /openapi.json post /v1/contracts/getNamedSchedule
openapi: 3.0.1
info:
  title: Metronome
  version: 1.0.0
servers:
  - url: https://api.metronome.com
    description: Production server
security:
  - bearerAuth: []
tags:
  - name: Webhooks
    description: >-
      Inspect webhook delivery history, notification payloads, and retry
      attempts for the last 30 days. See the [Webhooks
      guide](/guides/platform-configuration/webhooks/webhook-types) for
      notification types and delivery behavior.
  - name: Customers
    description: >-
      [Customers](https://docs.metronome.com/provisioning/create-customers/) in
      Metronome represent your users for all billing and reporting. Use these
      endpoints to create, retrieve, update, and archive customers and their
      billing configuration.
  - name: Billable metrics
    description: >-
      [Billable
      metrics](https://docs.metronome.com/understanding-metronome/how-metronome-works#billable-metrics)
      in Metronome represent the various consumption components that Metronome
      meters and aggregates.
  - name: Usage
    description: >-
      [Usage
      events](https://docs.metronome.com/connecting-metronome/send-usage-data/)
      are the basis for billable metrics. Use these endpoints to send usage
      events to Metronome and retrieve aggregated event data.
  - name: Products
    description: Products are the items that customers purchase.
  - name: Rate cards
    description: Rate cards are used to define default pricing for products.
  - name: Contracts
    description: >-
      A contract defines a customer’s products, pricing, discounts, commitments,
      and more. Use these endpoints to create and update contracts data.
  - name: Credits and commits
    description: Credits and commits are used to manage customer balances.
  - name: Invoices
    description: >-
      [Invoices](https://docs.metronome.com/invoicing/) reflect how much a
      customer spent during a period, which is the basis for billing. Metronome
      automatically generates invoices based upon your pricing, packaging, and
      usage events. Use these endpoints to retrieve invoices.
  - name: Alerts
    description: >-
      [Alerts](https://docs.metronome.com/connecting-metronome/alerts/) monitor
      customer spending, balances, and other billing factors. Use these
      endpoints to create, retrieve, and archive customer alerts. To view sample
      alert payloads by alert type, navigate
      [here.](https://docs.metronome.com/manage-product-access/create-manage-alerts/#webhook-notifications)
  - name: Custom fields
    description: >-
      [Custom fields](https://docs.metronome.com/integrations/custom-fields/)
      enable adding additional data to Metronome entities. Use these endpoints
      to create, retrieve, update, and delete custom fields.
  - name: Security
    description: >-
      [Security](https://docs.metronome.com/developer-resources/security/)
      endpoints allow you to retrieve security-related data.
  - name: Settings
    description: >-
      Use these endpoints to configure a billing API key, a webhook secret, or
      invoice finalization behavior.
  - name: Named schedules
    description: >-
      Named schedules are used for storing custom data that can change over
      time. Named schedules are often used in custom pricing logic.
paths:
  /v1/contracts/getNamedSchedule:
    post:
      tags:
        - Named schedules
      summary: Get a contract's named schedule
      description: >-
        Get a named schedule for the given contract. This endpoint's
        availability is dependent on your client's configuration.
      operationId: getContractNamedSchedule-v1
      requestBody:
        description: Which customer, contract, schedule name, and date to retrieve.
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/GetContractNamedSchedulePayload'
            example:
              customer_id: 9b85c1c1-5238-4f2a-a409-61412905e1e1
              contract_id: d7abd0cd-4ae9-4db7-8676-e986a4ebd8dc
              schedule_name: my-schedule
              covering_date: '2022-02-15T00:00:00Z'
      responses:
        '200':
          description: Success
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/NamedSchedule'
              example:
                data:
                  - starting_at: '2022-02-01T00:00:00Z'
                    ending_before: '2022-03-01T00:00:00Z'
                    value: my-value
components:
  schemas:
    GetContractNamedSchedulePayload:
      type: object
      required:
        - customer_id
        - contract_id
        - schedule_name
      properties:
        customer_id:
          type: string
          format: uuid
          description: ID of the customer whose named schedule is to be retrieved
        contract_id:
          type: string
          format: uuid
          description: ID of the contract whose named schedule is to be retrieved
        schedule_name:
          type: string
          description: The identifier for the schedule to be retrieved
        covering_date:
          type: string
          format: date-time
          description: >-
            If provided, at most one schedule segment will be returned (the one
            that covers this date). If not provided, all segments will be
            returned.
        properties:
          type: object
          additionalProperties:
            type: string
          description: >-
            A set of key-value pairs that qualifies which schedule should be
            applied when looking up a schedule by name.
    NamedSchedule:
      type: object
      required:
        - data
      properties:
        data:
          type: array
          items:
            type: object
            required:
              - starting_at
              - value
            properties:
              value: {}
              starting_at:
                type: string
                format: date-time
              ending_before:
                type: string
                format: date-time
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer

````