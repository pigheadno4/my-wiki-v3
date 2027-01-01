# Adyen documentation refresh · 2026-12-27

The two Adyen catalogs listed **3,264 pages**. **3,234** returned a usable article. The refresh added **2,682 dated snapshots**. All 3,219 existing snapshots retained their original hashes.

| Catalog | Listed | New | Changed | Unchanged | Unresolved |
| --- | ---: | ---: | ---: | ---: | ---: |
| Guides | 2,594 | 59 | 2,513 | 20 | 2 |
| API Explorer | 670 | 0 | 110 | 532 | 28 |
| Total | 3,264 | 59 | 2,623 | 552 | 30 |

[New and changed documents](../../../../scripts/manifests/adyen-2026-12-27.md) · [Review all pages](review.csv) · [File hashes](accepted-files.jsonl) · [Unresolved pages](unresolved.md)

## Changes since the last capture

For each URL the collector compared the response with its latest dated snapshot. The counts below describe text differences. They do not determine whether a product changed or whether a page needs ingestion.

- 16 changes were limited to publisher metadata and surrounding whitespace.
- 784 additional articles matched after ignoring Markdown link destinations, whitespace and the repeated SDK version instruction for language models.
- 1,823 changes remained after that check. These include revisions to examples and formatting.

Every changed snapshot has a unified diff under [diffs](diffs/). [Page results](results.jsonl) give the filename, byte offset, byte count and SHA-256 for each patch. Every patch was applied to the previous body and reproduced the response bytes. Newly stored snapshots preserve the response bytes after the provenance header.

## Coverage and verification

The [guide catalog](discovery/docs-llms.txt) and [API Explorer catalog](discovery/api-explorer-llms.txt) were fetched from [Adyen Docs](https://docs.adyen.com/llms.txt) and [Adyen API Explorer](https://docs.adyen.com/api-explorer/llms.txt). Both catalog downloads matched a second capture byte for byte. All 670 duplicated API prefixes were corrected. All 301 paths containing parameter placeholders were included. [Inventory](inventory.jsonl) records the listed URL, corrected URL, catalog line and prior snapshot.

The [15 URLs absent from the new catalogs](unlisted.jsonl) retain their historical snapshots. A catalog omission does not establish deprecation. The run requested only the current catalogs and their Markdown targets. Title-only responses are excluded from this round’s accepted files.

Checks covered the guide metadata, API operation titles, HTTP results, SHA-256 hashes and stored patches. They do not establish the factual accuracy of the articles. The wiki and GitHub sources were outside this collection. No ingestion or publication was performed.

[Run totals](summary.json) · [Network attempts](attempts.jsonl) · [Validation](validation.json) · [Prior hashes](../c70-discovery-2026-11-07/baseline-raw-hashes.json)
