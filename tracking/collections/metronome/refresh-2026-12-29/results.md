# Metronome raw refresh · December 29, 2026

**267 of 267 English pages passed collection checks.** The refresh added 267 dated snapshots. The totals include the 3 previously verified samples.

| Outcome | Pages |
| --- | ---: |
| New | 47 |
| Changed | 220 |
| Unchanged | 0 |
| Failed | 0 |
| Unattempted | 0 |

[New and changed pages](manifest.md) · [Every URL and result](review.csv) · [File hashes](accepted-files.jsonl) · [Validation](validation.json)

## Catalog coverage

The [reconciled inventory](inventory.json) contains 267 pages in both catalogs, 0 only in the Markdown index and 0 only in the sitemap. Compared with the previous collection, [the catalog comparison](discovery-changes.json) shows 47 additions and 6 absent page URLs. All [older snapshots for absent URLs](unlisted.json) are retained. A catalog omission alone does not establish retirement.

The [Markdown index](discovery/llms.txt) and [sitemap](discovery/sitemap.xml) agree after combining the two forms of the price adjustments URL. Neither catalog lists the two former standalone OpenAPI JSON files. They remain in the historical collection outside the page totals.

## What changed

All 267 responses include a publisher metadata block. Of the 220 revisions, 3 match the previous page after removing that block. Another 60 match after also removing a repeated Webhooks tag in the embedded schema. The other 157 contain further text differences. These comparisons leave the stored Markdown intact.

## Verification

All 321 files recorded before collection retained their SHA-256 hashes. The [page results](page-results.json) cover every selected URL exactly once. The response captures, stored files and previous versions were checked against their hashes. Each new or revised snapshot preserves the response bytes after the provenance header. All 220 unified diffs reproduced the corresponding normalized article text.

Replaying the entire collection from the captured responses produced [267 unchanged outcomes](unchanged-replay.jsonl) and no duplicate snapshots. The [Metronome validator](capsule-validation.txt) passed. Its list of raw pages without summaries is informational and includes older snapshots.

This round covers collection and file checks only. No wiki ingestion, commit or push was performed.
