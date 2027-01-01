---
title: "Stripe — Import data from Google Cloud Storage"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-data-import]
canonical_url: "https://docs.stripe.com/data/import-external-data/connectors/gcs"
raw_files:
  - "stripe-data-import-external-data-connectors-gcs-2026-12-29.md"
---

## December 29, 2026 · Import data from Google Cloud Storage

The Stripe Google Cloud Storage connector automates recurring file imports from a bucket, optionally filtered by object name prefix. The first import looks for eligible files modified in the past 90 days, then Stripe checks daily.

- Setup requires Stripe Dashboard admin access and permission to change the bucket’s IAM policy and settings. Enter the bucket name without `gs://` or a path and copy the complete `principalSet://` access identifier.
- Enable public access prevention and uniform bucket-level access before granting Stripe Storage Object Viewer and Storage Bucket Viewer. Both grants cover the entire bucket. Use a dedicated bucket if it contains other data and review the impact of settings changes on other applications.
- Files must be non-empty, at most 1 GiB, and use `.csv`, `.tsv`, `.json` or `.jsonl` with a format matching the selected template. Stripe skips empty objects, folder placeholders, oversized files and template mismatches. Correct format errors in the file or template.
- Preview shows a partial sample without saving or importing. Select **Done** to create the connection and start the first import. Changing the bucket, prefix or template doesn’t restart the 90-day lookback. Create a new connector to import a different dataset from the beginning.
- For faster imports, keep fewer than 50,000 objects under the prefix because Stripe lists them on each import. Deleting the connection stops imports. Remove both IAM grants separately to revoke access.

Evidence — [[raw/stripe-data-import-external-data-connectors-gcs-2026-12-29|Import data from Google Cloud Storage, December 29]] · Current capture dated December 29, 2026, lines 11–30 for prerequisites and file eligibility, 32–38 for connector setup, 40–76 for bucket settings and IAM grants, 78–84 for preview and import timing, 86–99 for maintenance and lookback behavior, 101–105 for delivery performance, and 107–111 for deletion and revocation.

## Related

[[stripe]] · [[stripe-data-import]]

## Raw Sources

- [[raw/stripe-data-import-external-data-connectors-gcs-2026-12-29|December 29, 2026 · Import data from Google Cloud Storage]]

