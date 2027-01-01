---
title: "Stripe — Stripe data"
type: source
date_ingested: 2026-12-31
original_format: webpage
tags: [stripe, stripe-financial-reporting]
canonical_url: "https://docs.stripe.com/data"
raw_files:
  - "stripe-data-2026-12-29.md"
  - "stripe-data-2026-11-07.md"
---

## December 29, 2026 · Stripe data

The December 29, 2026 Stripe data overview lists CSV for scheduled recurring exports and identifies a connector for recurring file imports from Google Cloud Storage into Stripe. It also guides readers to Dashboard reporting, programmatic queries and Data Pipeline exports.

Use Stripe Sigma for custom Dashboard reports and the programmatic data APIs for SQL queries, reports and schema browsing. Data Pipeline exports Stripe data to Postgres, warehouses or cloud storage. The Google Cloud Storage connector moves files in the opposite direction, from a bucket into Stripe.

On November 7, 2026, the scheduled reports row listed CSV or JSON (L59). On December 29, 2026, it lists CSV alone (L62). The overview no longer documents JSON for scheduled exports, but the edit does not establish that Stripe discontinued JSON support. December adds recurring Google Cloud Storage imports (L36–44) to the November connector list (L35–41). Both captures already describe outbound Google Cloud Storage sync (November L33, December L34). December also adds programmatic data APIs to the introduction (L13), repeating capabilities already listed under Get started in November (L17) and December (L18). The expanded Stripe Sigma name leaves the Presto v334 to Trino v414 migration unchanged (November L47, December L50).

Evidence — [[raw/stripe-data-2026-12-29|Stripe data, December 29]] · December 29, 2026, L9–14 and Get started L16–28, Export your Stripe data L30–34, Import and manage external data into Stripe L36–44, Query data L46–54 and Features L56–63.

## Related

[[stripe]] · [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-data-2026-12-29|December 29, 2026 · Stripe data]]

- [[raw/stripe-data-2026-11-07|Previous November 7 capture for comparison]]

