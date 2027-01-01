---
title: "Stripe — Adds the Queries and Reports API for querying your Stripe data with SQL"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-financial-reporting]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/data-api"
raw_files:
  - "stripe-changelog-endive-2026-10-28-data-api-2026-12-29.md"
---

## December 29, 2026 · Adds the Queries and Reports API for querying your Stripe data with SQL

Stripe’s October 28, 2026 preview introduces the `Queries and Reports API` (`/v2/data`) for SQL queries against your Stripe data and Stripe-defined reports. The release identifies it as the replacement for `/v1/sigma`, `/v1/reporting`, `/v2/data/reporting` and `/v2/reporting`.

- List or retrieve schemas to discover queryable tables and columns, or list and retrieve Stripe-defined reports. Create a query run or report run and poll until completion or listen for `v2.data.query_run.succeeded` or `v2.data.report_run.succeeded`, respectively. Download results as a file or request inline rows with `include[]=result.inline`. Request `include[]=sql` to inspect the SQL behind a report.
- Check your API version in Workbench. Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.preview`. Upgrade webhook endpoint versions and test the integration, including Connect if used. The language-specific instructions call for the latest SDK and a Workbench upgrade after testing, with 72 hours to roll back the API version.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-data-api-2026-12-29|Adds the Queries and Reports API for querying your Stripe data with SQL, December 29]] · What’s new, lines 9–18. Impact, line 22. Changes, lines 24–152. Upgrade, REST API lines 156–165 and language-specific instructions lines 167–242.

## Related

[[stripe]] · [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-data-api-2026-12-29|December 29, 2026 · Adds the Queries and Reports API for querying your Stripe data with SQL]]

