---
title: "Stripe — ACS SFTP Catalog Ingestion (Agent Side)"
type: source
date_ingested: 2026-05-12
date_updated: 2026-11-29
original_format: webpage
raw_files:
  - "stripe-agentic-commerce-concepts-catalog-feed-sftp-catalog-ingestion-2026-11-07.md"
  - "stripe-agentic-commerce-sftp-catalog-2026.md"
tags: [stripe, agentic-commerce, sftp, catalog, product-feed, agent, ingestion, manifest]
---

## Summary

[[stripe|Stripe]] delivers seller catalogs to an agent’s SFTP server. The [May 12, 2026 SFTP guide](https://docs.stripe.com/agentic-commerce/product-feed/sftp-catalog-ingestion) and the [November 7, 2026 catalog ingestion guide](https://docs.stripe.com/agentic-commerce/concepts/catalog-feed/sftp-catalog-ingestion) both describe a daily full snapshot and an opt-in hourly delta for changing fields such as price, availability and stock. This is the receiving side of the [[stripe-agentic-commerce-product-feed|catalog feed]].

## Delivery and validation

- Stripe uses SFTP on port 22 with Ed25519 authentication and disables passwords. The agent places the generated verification token in `stripe-verification.txt` at the SFTP root during onboarding and keeps it there. Syndication follows seller enablement and successful verification. Stripe creates the business profile subdirectory and feed directories. Read `merchant_metadata.json` before ingestion to confirm the business.
- Daily snapshots arrive in `/[stripe_profile_id]/catalog/`. Opt-in deltas arrive in the same profile’s `updates/`. Stripe overwrites each feed directory’s contents each cycle and does not retain previous batches. For catalogs over 100,000 rows Stripe might split the feed into shards.
- Ingest after `manifest.json` arrives. Stripe uploads it last, after the data files. If data appears without the manifest, the guide directs readers to Stripe Support.

## Manifest and CSV formats

The May manifest example shows `files` as an array of filename strings. The November manifest documents entries with `name`, `relative_path` and `absolute_path`, and directs readers to resolve each path using `relative_path` or `absolute_path`, since the filename alone lacks directory context. The capture comparison does not establish which existing deliveries have the newer shape. See May raw lines 66–85 and November raw lines 71–104.

Files are gzip-compressed UTF-8 CSVs with a header and standard quoting. Empty values are unset. Quote multi-value fields such as comma-separated image URLs. The November guide says to parse headers dynamically and ignore unknown columns (May raw lines 87–95 and November raw lines 106–116).

## Synchronization and deletion

- Treat the latest full Product Master Feed as authoritative. A full-feed row with `delete=true` removes the product or marks it inactive. A previously known product missing from that full feed is also removed or marked inactive. A product reappearing in a later full feed is active unless the delete flag is set.
- A delta updates existing products. Absence from a delta implies no change. For a field shared with the master feed, the newer successfully processed batch takes precedence.
- Deduplicate and record processed `batch_timestamp` values. Reprocessing a successful batch must not duplicate records or updates. When record-level timestamps are available, update a local record only if the incoming record is newer than the stored record (November raw line 237 and May raw line 213).

See November raw lines 186–205 and 207–239, and May raw lines 164–215.

## Detail locators

- Server setup, metadata examples and directories appear at November raw lines 11–69 and May raw lines 10–64.
- The master and delta field lists are at November raw lines 118–205 and May raw lines 97–181. Seller upload fields and destructive replace behavior have separate [[source-stripe-agentic-commerce-product-feed|seller-side documentation]].
- [[source-stripe-agentic-commerce-for-agents]] covers related agent onboarding.

## Raw Sources

- [[raw/stripe-agentic-commerce-concepts-catalog-feed-sftp-catalog-ingestion-2026-11-07|Stripe SFTP catalog ingestion guide, captured November 7, 2026]]
- [[raw/stripe-agentic-commerce-sftp-catalog-2026|Stripe SFTP catalog ingestion guide, captured May 12, 2026]]
