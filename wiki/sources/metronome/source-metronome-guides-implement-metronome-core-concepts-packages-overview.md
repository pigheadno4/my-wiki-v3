---
title: "Metronome Guide: Create Packages"
type: source
date_ingested: 2026-08-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.metronome.com/guides/implement-metronome/core-concepts/packages-overview"
raw_files:
  - "metronome/guides/implement-metronome/core-concepts/packages-overview-2026-12-29.md"
  - "metronome/guides/implement-metronome/core-concepts/packages-overview-2026-07-13.md"
tags: [metronome, packages, aliases, contracts, rate-cards, pricing]
---

## December 29, 2026 · Create packages

Create a reusable package of contract terms on one Metronome rate card, then provision customers by package ID or alias. The December 29, 2026 guide describes how to customize an individual contract during provisioning.

- Before calling `/packages/create`, connect usage events and have a billable metric, product and rate card. Omit `customer_id` and customer billing configuration. Use `starting_at_offset` from contract start and `duration` from that offset, or `date_offset` for a point in time. Rate overrides may use relative or absolute dates.
- At `/contracts/create`, you can set initial subscription quantity or `seat_ids`, add terms, or use a transition to end an existing contract as the new one starts. To replace the package billing provider, use `set_billing_provider_configuration` with a `billing_provider_configuration_id` or both `billing_provider` and `delivery_method`. Set `billing_provider_configuration_id` to `null` for no provider.
- Packages cannot be edited. Create a new package and schedule the same alias for future signups. To change an existing customer's terms, provision a new package or edit the underlying contract. Package-term custom fields pass to contracts. Only the inherited contract values can subsequently be updated through `/customFields/setValues`.

On 2026-07-13, the guide allowed a package ID or alias and `transition` but warned that additional terms would return HTTP 400 (lines 130–134). On 2026-12-29, it describes provisioning customizations and shows a subscription alias used to set the initial quantity to 10 (lines 95–98 and 139–165). The cohort lookup spelling changed from `/packages/listContractsonPackage` to `/packages/listContractsOnPackage` (July line 181, December line 212). Both captures retain immutable packages and scheduled alias rollouts (July lines 138–139 and 175, December lines 169 and 206).

Evidence — [[raw/metronome/guides/implement-metronome/core-concepts/packages-overview-2026-12-29|Create packages, December 29]] · December 29 lines 23–38 and 111–118 cover prerequisites and timing. See “Provision customers with a package” lines 120–165, “Update package pricing” lines 167–206 and “View and manage packages” lines 208–218. Package-term custom fields appear at lines 220–224.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This guide defines a package as a reusable, time-relative set of contract terms for provisioning cohorts with the same contract structure while maintaining one rate card. The package is created without a customer or customer billing configuration; a later contract-create call binds the selected package to a customer and absolute contract start.

## Query-critical facts

- Package creation requires connected usage events, a billable metric, a product, and a rate card. `/packages/create` can encode default duration and payment terms, billing provider, rate-card choice, commits, credits, subscriptions, threshold billing, scheduled charges, and rate overrides.
- Package terms use relative timing: `starting_at_offset` derives a term start from contract start, `duration` derives its exclusive end from that offset, and `date_offset` represents point-in-time terms without duration. Package aliases can replace generated IDs in contract provisioning.
- Customers are provisioned through `/contracts/create`. When a package is selected, Metronome currently accepts only `package_id` or `package_alias` plus `transition`; combining additional terms with package provisioning returns HTTP 400. The resulting contract retains an attached package ID visible in the app, data export, and API.
- Packages cannot be edited after creation. Pricing evolution uses a new package and an effective-dated alias schedule; unchanged alias-based provisioning selects the new package for new customers after its effective time. Existing contracts are not described as automatically rewritten: the guide instead directs operators to provision with a new package or edit an underlying contract.
- Package-term custom fields pass down to associated contracts. Package custom fields cannot be updated after being set, while the contract-level values created from them can be updated through `/customFields/setValues`; the listed supported package-term entities are commit, credit, scheduled charge, and subscription.

## Material boundaries

This guide is a workflow and example authority, not the complete schemas for package creation, contract creation, aliases, rates, terms, or custom fields. It does not define alias uniqueness or overlap resolution, selection behavior exactly at an effective-time boundary, package-create validation and errors, concurrent version rollout, rollback, propagation timing, or whether later rate-card changes alter already-provisioned contracts. The package examples do not establish accounting, tax, provider-delivery, payment-success, entitlement, or revenue-recognition outcomes.

## Raw-detail coverage map

Use the raw page for the complete UI sequence; both curl examples; all example amounts, dates, IDs, schedules, subscription and credit fields; the exact relative-time field examples; package listing and cohort-management endpoints; and the full package-term custom-field entity list. Dedicated API references remain authoritative for complete request, response, error, and concurrency contracts.

## Related

- Company: [[metronome]]
- Primary concepts: [[metronome-packages-and-aliases]], [[metronome-customers-and-contracts]], [[metronome-products-and-rate-cards]]
- Secondary concept: [[metronome-custom-fields]]

## Raw Sources

- [[raw/metronome/guides/implement-metronome/core-concepts/packages-overview-2026-12-29|December 29, 2026 · Create packages]]

- [[raw/metronome/guides/implement-metronome/core-concepts/packages-overview-2026-07-13|2026-07-13 snapshot - package definition, creation and provisioning flow, immutable versioning, alias rollout, and term custom fields]]
