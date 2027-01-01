---
title: "Metronome — Staging ABS"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [metronome, metronome-reporting-and-analytics]
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/destinations/staging-abs"
raw_files:
  - "metronome/guides/reporting-insights/data-export/destinations/staging-abs-2026-12-29.md"
---

## December 29, 2026 · Staging ABS

Metronome’s Staging ABS guide shows how to prepare an Azure Blob Storage container for temporary storage during data export. Some sources or destinations without built-in staging resources require this bucket for data transfer.

- Enable storage account key access and the Data Lake Storage Gen2 hierarchical namespace. Disable soft delete for blobs, containers and file shares.
- You may disable the option that allows public access on containers. Separately, the guide suggests allowing network access from all networks so the destination can reach the storage account.
- Create a container and generate a shared access signature (SAS) for Blob and File services and Container and Object resources. The specified permissions include Permanently Delete. Choose start and expiry times based on your security needs and record the SAS token.

Evidence — [[raw/metronome/guides/reporting-insights/data-export/destinations/staging-abs-2026-12-29|Staging ABS, December 29]] · Create storage account, lines 21–34. Create bucket and access token, lines 36–45, especially line 41 for the full permission list. You're done!, lines 47–49.

## Related

[[metronome]] · [[metronome-reporting-and-analytics]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/destinations/staging-abs-2026-12-29|December 29, 2026 · Staging ABS]]

