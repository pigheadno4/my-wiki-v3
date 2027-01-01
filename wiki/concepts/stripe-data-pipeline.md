---
title: "Stripe Data Pipeline"
type: concept
category: technology
tags: [stripe, stripe-data-pipeline]
---

## Overview

Stripe Data Pipeline has two sync models. The public-preview Postgres sync continuously copies selected public Stripe API resources that support list endpoints. It excludes derived reporting datasets. Analytical exports to a warehouse or cloud storage include API-backed and derived reporting data, with availability varying by region and product. The models differ in schema, update timing and completeness. See the [[source-stripe-data-data-pipeline#December 29, 2026 · Data Pipeline|model comparison]] and [[source-stripe-data-data-pipeline-real-time-sync-to-postgres#December 29, 2026 · Real-time sync to Postgres|Real-time sync to Postgres]].

## December 2026 documentation

- [[source-stripe-data-data-pipeline#December 29, 2026 · Data Pipeline|Data Pipeline]] — Use the Stripe Data Pipeline overview to compare public-preview Postgres sync with warehouse and cloud storage exports by coverage, schema, freshness and completeness.

- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres#December 29, 2026 · Real-time sync to Postgres|Real-time sync to Postgres]] — Use the Stripe Data Pipeline public-preview Postgres guide to select eligible tables and check which creates or updates can take up to 10 minutes.
