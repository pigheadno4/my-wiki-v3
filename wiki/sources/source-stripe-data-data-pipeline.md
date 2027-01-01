---
title: "Stripe — Data Pipeline"
type: source
date_ingested: 2026-12-31
original_format: webpage
tags: [stripe, stripe-data-pipeline]
canonical_url: "https://docs.stripe.com/data/data-pipeline"
raw_files:
  - "stripe-data-data-pipeline-2026-12-29.md"
  - "stripe-data-data-pipeline-2026-11-07.md"
---

## December 29, 2026 · Data Pipeline

Choose a Stripe Data Pipeline sync model before setting up a destination. Real-time Postgres sync serves application queries, while analytical exports to a warehouse or cloud storage support reporting with different datasets, schemas and freshness rules.

- Real-time Postgres sync maps public Stripe API resources with list endpoints to tables and excludes derived reporting datasets. Updates usually take a few seconds. During public preview, some operations can take up to 10 minutes and a row can temporarily show an earlier state.
- Analytical exports include API-backed and derived reporting tables, including Revenue Recognition and fee reporting. Availability varies by region and product. Cadence and freshness vary by dataset and are measured in hours.
- `Data landed` records delivery time. For API-backed exports, `Data as of` indicates the time through which the snapshot includes all data. Its meaning varies for derived datasets.

November 7, 2026 described sending “all your Stripe data” without code and linked to public-preview Postgres sync and recurring cloud storage exports (lines 9–23). December 29, 2026 retains those routes and the no-code description, qualifies coverage by sync model and adds a comparison of workloads, schemas, timing and completeness (lines 9–35). The new guidance explains how to select a model before destination setup. It does not establish a rollout or a change in actual dataset availability.

Evidence — [[raw/stripe-data-data-pipeline-2026-12-29|Data Pipeline, December 29]] · December 29, 2026, introduction at line 9, Choose your sync model at lines 11–21 and Get started at lines 23–35.

## Related

[[stripe]] · [[stripe-data-pipeline]]

## Raw Sources

- [[raw/stripe-data-data-pipeline-2026-12-29|December 29, 2026 · Data Pipeline]]

- [[raw/stripe-data-data-pipeline-2026-11-07|Previous November 7 capture for comparison]]

