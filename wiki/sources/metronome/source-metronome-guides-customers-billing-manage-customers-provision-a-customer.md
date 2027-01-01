---
title: "Metronome Provision a Customer and Contract"
type: source
date_ingested: 2026-09-07
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.metronome.com/guides/customers-billing/manage-customers/provision-a-customer"
raw_files:
  - "metronome/guides/customers-billing/manage-customers/provision-a-customer-2026-12-29.md"
  - "metronome/guides/customers-billing/manage-customers/provision-a-customer-2026-08-28.md"
tags: [metronome, customers, contracts, ingest-aliases, billing-providers, usage-filters]
---

## December 29, 2026 · Provision a customer

Create a Metronome customer and provision at least one contract based on a rate card to start metering and rating for billing. The guide covers matching usage to customers, choosing a billing destination per contract and timing contract changes for immediate upgrades.

- Connect usage events and prepare a billable metric, product and rate card. Adding an ingest alias can associate earlier usage with the customer. Connect the billing system before adding a customer configuration, then select it on the contract. Under the beta archival rules, archiving a configuration attached to an active contract immediately stops billing to that destination and prevents assigning a replacement on that contract.
- Millisecond-aligned contract starts and ends are in public preview. Pass `allow_subhour_alignment: true` and cycle service periods on the hour. By default, Metronome blocks creation if the rate card has more than 15 billable metrics or the customer already has two active contracts with a sub-hour start or end. By default, a transition starting off the hour is also blocked when two other draft invoices have a sub-hour start or end. Count only those drafts on the source contract and its two immediate predecessors in the transition chain. Check hour-rounding rules for rollover access and package durations.
- For recurring fixed fees on usage invoices, Metronome recommends subscriptions with `billing_cycle_config.invoice_placement` set to `ON_USAGE_INVOICE`. Use `scheduled_charges_on_usage_invoices` for one-time scheduled charges and commit purchases. Consolidation requires the scheduled date to match the usage period’s exclusive end day and the usage invoice to remain unfinalized. Contract usage filters can cause invoice computation errors with `LATEST` metrics.

The 2026-08-28 guide illustrated recurring scheduled fees and went directly from contract creation to invoice consolidation (lines 144–145, 194–232). The 2026-12-29 guide adds public-preview rules for sub-hour contract boundaries and recommends subscriptions for recurring fixed fees on usage invoices (lines 225–352, 360). The AWS Marketplace customer example also adds `aws_customer_account_id` and `aws_license_arn` (2026-08-28 lines 107–116, 2026-12-29 lines 115–126).

Evidence — [[raw/metronome/guides/customers-billing/manage-customers/provision-a-customer-2026-12-29|Provision a customer, December 29]] · 2026-12-29 lines 19–30 cover prerequisites, 36–52 ingest aliases, 91–137 billing destinations and archival, 139–223 contract creation, 225–352 millisecond alignment and limits, 354–373 invoice consolidation and 406–452 usage filters.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This guide is an end-to-end entry point for provisioning a Metronome customer and the contracts that govern rating and billing. It helps locate the customer identity and ingest-alias workflow, billing-destination setup, contract terms, invoice consolidation, discounts, usage filters, and custom-field examples.

## Provisioning flow

A Metronome customer is an invoice recipient and may represent a user, enterprise, API key, or another organization-defined entity. Provisioning consists of creating that customer and configuring at least one contract before metering and rating begin; multiple contracts can be attached when the commercial model requires them.

Ingest aliases preserve an application's customer identifiers while routing usage to the matching Metronome customer. The guide also uses aliases to model enterprise sub-organizations and says that adding an alias later retroactively associates earlier usage carrying that alias.

A customer may hold multiple `customer_billing_provider_configurations`, while each contract selects the configuration for its billing destination. Creating an AWS configuration on the customer does not itself route billing to AWS: a contract must select it.

> [!warning] Beta billing-configuration archival
> The guide labels this behavior **BETA**. Archiving a billing configuration that is attached to an active contract immediately archives it on that contract and stops billing to the associated destination. The guide says a new billing-provider configuration cannot then be provisioned on that contract.

## Contract and invoice choices

Contracts build on rate cards and can include commits, scheduled charges, discounts, overrides, invoice schedules, and usage filters. Scheduled charges consolidate onto usage invoices only under the timing and invoice-finalization conditions documented in the raw section **Consolidate usage and scheduled invoices**.

Usage filters route selected usage among a customer's contracts and can be changed on a schedule.

> [!warning] Usage-filter compatibility
> Contract-level usage filters are not compatible with `LATEST` billable metrics; the guide warns that combining them can cause invoice computation errors.

## Raw detail map

Use the immutable raw snapshot for implementation detail and worked payloads; this guide is not a substitute for the dedicated API schema authorities.

- **Create a customer** — prerequisites, ingest-alias hierarchy and retroactive association, app steps, customer-creation API example, and custom fields.
- **Add a billing configuration to a customer** — connected-system prerequisite, AWS Marketplace example, later configuration, and archival behavior.
- **Provision a customer contract** — rate-card relationship, app flow, and the contract-create example with a prepaid commit, scheduled fee, and usage statement schedule.
- **Consolidate usage and scheduled invoices** — consolidation conditions and invoice-timing example.
- **Add contract discounts and overrides** — edit flow and multiplier-override example.
- **Create a usage filter** — multi-contract routing, scheduled filter update, streaming/SQL metric requirements, and the `LATEST` limitation.
- **Add custom fields** — downstream metadata example for CRM and revenue-recognition workflows.

## Related

- Company: [[metronome]]
- Main concept: [[metronome-customers-and-contracts]]
- Navigation: [[metronome-event-ingestion]], [[metronome-integrations]], [[metronome-invoicing]], [[metronome-billable-metrics]]
- Dedicated authorities: [[source-metronome-api-reference-customers-create-a-customer]], [[source-metronome-api-reference-contracts-create-a-contract]], [[source-metronome-api-reference-customers-set-billing-provider-configurations-for-a-customer]]

## Raw Sources

- [[raw/metronome/guides/customers-billing/manage-customers/provision-a-customer-2026-12-29|December 29, 2026 · Provision a customer]]

- [[raw/metronome/guides/customers-billing/manage-customers/provision-a-customer-2026-08-28|2026-08-28 snapshot — customer and contract provisioning guide]]
