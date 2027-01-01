---
title: "Metronome — Big Query"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [metronome, metronome-reporting-and-analytics]
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/destinations/bigquery"
raw_files:
  - "metronome/guides/reporting-insights/data-export/destinations/bigquery-2026-12-29.md"
---

## December 29, 2026 · Big Query

The Metronome Big Query guide configures BigQuery as a data export destination and a Cloud Storage bucket for staging. The person setting up the export grants access in Google Cloud and securely shares the connection details with Metronome.

- For the preferred role-based setup, obtain the syncing service’s account name. Grant that account Service Account User and Service Account Token Creator on the project service account you create. Record the new account’s distinct email. A JSON key for direct sign-in is an alternative.
- By default, the project service account gets BigQuery User so it can create a dataset and become its Data Owner. For an existing dataset, grant it BigQuery Data Owner on that dataset and retain `bigquery.jobs.create` on the project. The guide also lists minimum permissions for each case.
- Grant the project service account Storage Admin on the staging bucket. Choose a BigQuery-supported location matching any existing destination dataset. A new dataset uses the bucket’s location.

Evidence — [[raw/metronome/guides/reporting-insights/data-export/destinations/bigquery-2026-12-29|Big Query, December 29]] · Lines 19–82 cover account access and dataset permissions. Lines 84–104 cover staging and region selection. Lines 108–117 cover the project ID and secure handoff.

## Related

[[metronome]] · [[metronome-reporting-and-analytics]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/destinations/bigquery-2026-12-29|December 29, 2026 · Big Query]]

