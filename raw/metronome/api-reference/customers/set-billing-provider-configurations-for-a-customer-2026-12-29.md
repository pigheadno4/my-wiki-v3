<!-- Source URL: https://docs.metronome.com/api-reference/customers/set-billing-provider-configurations-for-a-customer.md -->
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

# Set billing provider configurations for a customer

> Create a billing configuration for a customer. Once created, these configurations are available to associate to a contract and dictates which downstream system to collect payment in or send the invoice to. You can create multiple configurations per customer. The configuration formats are distinct for each downstream provider.

### Use this endpoint to:
- Add the initial configuration to an existing customer. Once created, the billing configuration can then be associated to the customer's contract.
- Add a new configuration to an existing customer. This might be used as part of an upgrade or downgrade workflow where the customer was previously billed through system A (e.g. Stripe) but will now be billed through system B (e.g. AWS). Once created, the new configuration can then be associated to the customer's contract.
- Multiple configurations can be added per destination. For example, you can create two Stripe billing configurations for a Metronome customer that each have a distinct `collection_method`.

### Delivery method options:
- `direct_to_billing_provider`: Use when Metronome should send invoices directly to the billing provider's API (e.g., Stripe, NetSuite). This is the most common method for automated billing workflows.
- `aws_sqs`: Use when you want invoice data delivered to an AWS SQS queue for custom processing before sending to your billing system.
- `aws_sns`: Use when you want invoice notifications published to an AWS SNS topic for event-driven billing workflows.

### Key response fields: 
The id for the customer billing configuration. This id can be used to associate the billing configuration to a contract.

### Usage guidelines:
Must use the `delivery_method_id` if you have multiple Stripe accounts connected to Metronome.




## OpenAPI

````yaml /openapi.json post /v1/setCustomerBillingProviderConfigurations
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
  /v1/setCustomerBillingProviderConfigurations:
    post:
      tags:
        - Customers
      summary: Set billing provider configurations for a customer
      description: >
        Create a billing configuration for a customer. Once created, these
        configurations are available to associate to a contract and dictates
        which downstream system to collect payment in or send the invoice to.
        You can create multiple configurations per customer. The configuration
        formats are distinct for each downstream provider.


        ### Use this endpoint to:

        - Add the initial configuration to an existing customer. Once created,
        the billing configuration can then be associated to the customer's
        contract.

        - Add a new configuration to an existing customer. This might be used as
        part of an upgrade or downgrade workflow where the customer was
        previously billed through system A (e.g. Stripe) but will now be billed
        through system B (e.g. AWS). Once created, the new configuration can
        then be associated to the customer's contract.

        - Multiple configurations can be added per destination. For example, you
        can create two Stripe billing configurations for a Metronome customer
        that each have a distinct `collection_method`.


        ### Delivery method options:

        - `direct_to_billing_provider`: Use when Metronome should send invoices
        directly to the billing provider's API (e.g., Stripe, NetSuite). This is
        the most common method for automated billing workflows.

        - `aws_sqs`: Use when you want invoice data delivered to an AWS SQS
        queue for custom processing before sending to your billing system.

        - `aws_sns`: Use when you want invoice notifications published to an AWS
        SNS topic for event-driven billing workflows.


        ### Key response fields: 

        The id for the customer billing configuration. This id can be used to
        associate the billing configuration to a contract.


        ### Usage guidelines:

        Must use the `delivery_method_id` if you have multiple Stripe accounts
        connected to Metronome.
      operationId: setCustomerBillingProviderConfigurations-v1
      requestBody:
        description: The details of the billing provider configurations to insert
        content:
          application/json:
            schema:
              type: object
              required:
                - data
              properties:
                data:
                  type: array
                  items:
                    $ref: >-
                      #/components/schemas/CustomerBillingProviderConfigurationInput
            example:
              data:
                - customer_id: 4db51251-61de-4bfe-b9ce-495e244f3491
                  billing_provider: stripe
                  configuration:
                    stripe_customer_id: cus_1234
                    stripe_collection_method: charge_automatically
                    leave_stripe_invoices_in_draft: true
                  delivery_method: direct_to_billing_provider
                - customer_id: 4db51251-61de-4bfe-b9ce-495e244f3491
                  billing_provider: aws_marketplace
                  configuration:
                    aws_customer_id: ABC123ABC12
                    aws_product_code: my_product
                    aws_region: us-west-1
                    aws_customer_account_id: '123456789012'
                    aws_license_arn: >-
                      arn:aws:license-manager::111122223333:license:l-0abc123def4567890
                  delivery_method: direct_to_billing_provider
                - customer_id: 4db51251-61de-4bfe-b9ce-495e244f3491
                  billing_provider: azure_marketplace
                  configuration:
                    azure_subscription_id: my_subscription
                  delivery_method_id: 5b9e3072-415b-4842-94f0-0b6700c8b6be
                - customer_id: 4db51251-61de-4bfe-b9ce-495e244f3491
                  billing_provider: aws_marketplace
                  configuration:
                    aws_customer_id: ABC123ABC12
                    aws_product_code: my_product
                    aws_region: us-west-1
                    aws_is_subscription_product: true
                  delivery_method: direct_to_billing_provider
                - customer_id: 4db51251-61de-4bfe-b9ce-495e244f3491
                  billing_provider: gcp_marketplace
                  configuration:
                    gcp_entitlement_id: my_entitlement
                    gcp_service_name: my.service.endpoint.goog
                  delivery_method: direct_to_billing_provider
                - customer_id: 4db51251-61de-4bfe-b9ce-495e244f3491
                  billing_provider: netsuite
                  configuration:
                    netsuite_customer_id: '12345'
                  delivery_method: direct_to_billing_provider
      responses:
        '200':
          description: Success
          content:
            application/json:
              schema:
                type: object
                required:
                  - data
                properties:
                  data:
                    type: array
                    items:
                      $ref: >-
                        #/components/schemas/CustomerBillingProviderConfigurationOutput
        '400':
          description: Bad request
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Error'
        '500':
          description: Internal server error
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Error'
components:
  schemas:
    CustomerBillingProviderConfigurationInput:
      type: object
      properties:
        billing_provider:
          $ref: '#/components/schemas/BillingProviderType'
          description: The billing provider set for this configuration.
        customer_id:
          type: string
          format: uuid
        tax_provider:
          $ref: '#/components/schemas/TaxProviderType'
          x-mint:
            metadata:
              tag: Beta
          description: >-
            Specifies which tax provider Metronome should use for tax
            calculation when billing through Stripe. This is only supported for
            Stripe billing provider configurations.
        configuration:
          type: object
          additionalProperties: true
          description: >-
            Configuration for the billing provider. The structure of this object
            is specific to the billing provider and delivery method combination.
            Defaults to an empty object, however, for most billing provider +
            delivery method combinations, it will not be a valid configuration. 
            For AWS marketplace configurations, the aws_is_subscription_product
            flag can be used to indicate a product with usage-based pricing. 
            More information can be found
            [here](https://docs.metronome.com/integrations/marketplace-integrations/aws#provision-aws-marketplace-customers-in-metronome%E2%80%8B).
          example:
            - aws_customer_id: ABC123ABC12
              aws_product_code: my_product
              aws_region: us-west-1
              aws_customer_account_id: '123456789012'
              aws_license_arn: >-
                arn:aws:license-manager::111122223333:license:l-0abc123def4567890
            - azure_subscription_id: my_subscription
            - gcp_entitlement_id: my_entitlement
              gcp_service_name: my_service
            - stripe_collection_method: charge_automatically
              leave_stripe_invoices_in_draft: true
            - netsuite_customer_id: '12345'
        delivery_method_id:
          type: string
          format: uuid
          description: >-
            ID of the delivery method to use for this customer. If not provided,
            the `delivery_method` must be provided.
        delivery_method:
          $ref: '#/components/schemas/BillingProviderDeliveryMethodType'
          description: >-
            The method to use for delivering invoices to this customer. If not
            provided, the `delivery_method_id` must be provided.
        unbillable_invoices_configuration:
          x-mint:
            metadata:
              tag: Beta
          type: array
          items:
            $ref: '#/components/schemas/UnbillableInvoiceRule'
          description: >-
            Rules that stop matching invoices from being sent to the billing
            provider. Supported for Stripe, NetSuite, AWS Marketplace, Azure,
            and GCP billing provider configurations. When omitted, every invoice
            is sent to the billing provider. Stripe invoices can be force-sent
            after a rule suppresses them.
          example:
            - invoice_type: USAGE
            - invoice_type: USAGE
              fiat_credit_type_id: 2714e483-4ff1-48e4-9e25-ac732e8f24f2
              max_amount: 1000
            - invoice_type: SCHEDULED
              fiat_credit_type_id: 2714e483-4ff1-48e4-9e25-ac732e8f24f2
      required:
        - billing_provider
        - customer_id
    CustomerBillingProviderConfigurationOutput:
      type: object
      properties:
        id:
          type: string
          format: uuid
          description: ID of the created configuration
        billing_provider:
          $ref: '#/components/schemas/BillingProviderType'
          type: string
          description: The billing provider set for this configuration.
        customer_id:
          type: string
          format: uuid
          description: ID of the customer this configuration is associated with.
        configuration:
          type: object
          additionalProperties: true
          description: >-
            Configuration for the billing provider. The structure of this object
            is specific to the billing provider and delivery method combination.
        delivery_method_id:
          type: string
          format: uuid
          description: ID of the delivery method used for this customer configuration.
        tax_provider:
          $ref: '#/components/schemas/TaxProviderType'
          description: The tax provider set for this configuration.
    Error:
      required:
        - message
      type: object
      properties:
        message:
          type: string
    BillingProviderType:
      type: string
      enum:
        - aws_marketplace
        - stripe
        - netsuite
        - custom
        - azure_marketplace
        - quickbooks_online
        - workday
        - gcp_marketplace
        - metronome
      x-mint-enum:
        netsuite:
          - client_id:11db091c-975b-4908-9f67-b1ceb126acdf
        custom:
          - client_id:11db091c-975b-4908-9f67-b1ceb126acdf
        workday:
          - client_id:11db091c-975b-4908-9f67-b1ceb126acdf
        gcp_marketplace:
          - client_id:11db091c-975b-4908-9f67-b1ceb126acdf
    TaxProviderType:
      type: string
      enum:
        - anrok
        - avalara
        - stripe
    BillingProviderDeliveryMethodType:
      type: string
      enum:
        - direct_to_billing_provider
        - aws_sqs
        - aws_sns
    UnbillableInvoiceRule:
      type: object
      description: >-
        An individual rule that, when evaluated to true, indicates that any
        invoices for this billing provider will not be sent to its associated
        destination for the associated contract. Rules only apply to the
        specified `invoice_type` (or all invoices if omitted) and
        `fiat_credit_type_id` (or all invoices if omitted). Rule precedence is
        evaluated from more specific to less specific. This method will fail
        with a 400 if multiple rules with the same specificity are included.
      required:
        - invoice_type
      properties:
        invoice_type:
          type: string
          enum:
            - USAGE
            - SCHEDULED
            - usage
            - scheduled
          description: The type of invoice this rule applies to.
        fiat_credit_type_id:
          type: string
          format: uuid
          description: >-
            Restricts the rule to invoices in this fiat currency. Omit for a
            catch-all rule that applies to every currency of the `invoice_type`.
            Required when `max_amount` is set.
        max_amount:
          type: number
          description: >-
            A positive decimal, in the units of `fiat_credit_type_id`. Only
            invoices whose total is at or below this amount are suppressed; a
            higher total is still sent to the billing provider. When omitted,
            every matching invoice is suppressed regardless of amount.
      example:
        invoice_type: USAGE
        fiat_credit_type_id: 2714e483-4ff1-48e4-9e25-ac732e8f24f2
        max_amount: 1000
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer

````