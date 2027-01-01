# PayPal developer documentation refresh · 2026-12-26

Saved 1,940 verified Markdown files under [raw/paypal-new](../../../../../../raw/paypal-new). Of the 802 previously captured URLs that remain listed, 798 were refreshed. The other four retain their July versions.

Collected from the [PayPal developer catalog](https://developer.paypal.com/llms.txt) in the PayPal-new worktree. The July 15 captures, the legacy collection and PayPal.ai remain unchanged. This round covers Markdown exports only.

## Results

| Pages checked | New | Changed | Unchanged | Failed | Pending |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4,815 | 1,142 | 798 | 0 | 2,875 | 0 |

These counts compare each URL with its last accepted version before this refresh. Repeated checks count once. The collector saved 1,940 files. The [accepted files](accepted-files.jsonl) record the hash of the decoded response in `content_sha256` and the stored file hash in `raw_sha256`. The collector adds three provenance lines and normalizes trailing whitespace in the stored file. The [content diff](content.diff) omits collection headers.

The [page results](results.jsonl) include the latest outcome and the run history for every selected URL.

See the [failure list](failures.jsonl) for 2,875 URLs without a verified export. Each entry records the requested URL, any prior capture, and the outcome of each run.

## Coverage against the previous round

| July status | Listed now | Captured now | Unresolved |
| --- | ---: | ---: | ---: |
| Previously captured | 802 | 798 | 4 |
| Previously listed without a capture | 2,606 | 0 | 2,606 |
| Newly listed | 1,407 | 1,142 | 265 |
| **Total** | **4,815** | **1,940** | **2,875** |

## Unresolved Markdown exports

| Outcome | API paths | SDK paths | Braintree GraphQL | Other paths | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Empty response | 2,135 | 376 | 0 | 0 | 2,511 |
| Different destination | 300 | 23 | 0 | 0 | 323 |
| HTTP 429 | 0 | 0 | 0 | 39 | 39 |
| HTTP 404 | 0 | 0 | 1 | 0 | 1 |
| Network timeout | 0 | 0 | 0 | 1 | 1 |
| **Total** | 2,435 | 399 | 1 | 40 | 2,875 |

PayPal returned HTTP 200 with an empty body for 2,095 definition URLs and 416 error reference URLs.

All 323 redirected requests led to 25 parent pages saved separately. The parent pages were not duplicated under individual operation URLs.

A failed Markdown export does not establish that the corresponding documentation has been removed. No HTML, API specifications or GitHub files were used as substitutes.

## Catalog coverage

The [verified inventory](../../../inventories/discovery-2026-12-26T042510017858Z/pages.jsonl) contains 4,815 unique pages from 11 stable catalogs. The [sitemap](https://developer.paypal.com/sitemap.xml) includes all selected pages. The homepage is the only sitemap-only URL and was excluded. See the [coverage audit](../../../inventories/discovery-2026-12-26T042510017858Z/coverage-summary.json).

Compared with the [July inventory](../../../inventories/discovery-2026-07-15T141831514696Z/pages.jsonl), 3,408 URLs remain listed, 1,407 are newly listed and 447 are no longer listed. All 135 existing captures for unlisted URLs were retained. A listing change alone does not establish a content change or a page removal.

See [newly listed URLs](listed-since-july.txt) and [previously listed URLs](no-longer-listed.jsonl).

| Catalog | Listed | New | Changed | Unchanged | Failed | Pending |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `braintree/graphql/reference` | 907 | 906 | 0 | 0 | 1 | 0 |
| `developer-resources` | 311 | 18 | 293 | 0 | 0 | 0 |
| `get-started` | 5 | 4 | 1 | 0 | 0 | 0 |
| `other` | 2,907 | 32 | 41 | 0 | 2,834 | 0 |
| `payments` | 357 | 148 | 169 | 0 | 40 | 0 |
| `platforms/developer-resources` | 1 | 0 | 1 | 0 | 0 | 0 |
| `platforms/get-started` | 9 | 1 | 8 | 0 | 0 | 0 |
| `platforms/payments` | 149 | 5 | 144 | 0 | 0 | 0 |
| `platforms/revenue` | 51 | 1 | 50 | 0 | 0 | 0 |
| `revenue` | 118 | 27 | 91 | 0 | 0 | 0 |

## Run reconciliation

The collector compares each response with the latest accepted version at the time of that run. Numbers here include repeated checks.

| Run | Selected | New | Changed | Unchanged | Failed |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Sample 1](../../../runs/run-2026-12-26T042547870233Z/summary.json) | 10 | 2 | 7 | 0 | 1 |
| [Sample 2](../../../runs/run-2026-12-26T042606002138Z/summary.json) | 10 | 0 | 0 | 9 | 1 |
| [Full inventory](../../../runs/run-2026-12-26T042845904453Z/summary.json) | 4,815 | 1,140 | 791 | 9 | 2,875 |
| [Retry 1](../../../runs/run-2026-12-26T044400238495Z/summary.json) | 41 | 0 | 0 | 0 | 41 |

Both samples selected the same ten URLs. Nine passed Markdown validation on both checks and had identical stored bytes after the second check. The Braintree GraphQL index returned HTTP 404 in both samples, the full run and the retry. All 906 individual GraphQL pages passed source and title checks. Each completed run has one terminal result per selected URL. The catalog snapshots, inventory hashes and prior files passed integrity checks.

The following previously captured pages still have a temporary error. Their July versions remain available.

- [v5/pay-later/reference](../../../../../../raw/paypal-new/v5/pay-later/reference-2026-07-15.md)
- [v5/save-payment-methods/overview](../../../../../../raw/paypal-new/v5/save-payment-methods/overview-2026-07-15.md)
- [v5/venmo/integrate](../../../../../../raw/paypal-new/v5/venmo/integrate-2026-07-15.md)
- [v5/venmo/overview](../../../../../../raw/paypal-new/v5/venmo/overview-2026-07-15.md)

The [retry list](retry-later.txt) contains 40 Markdown URLs that still returned a temporary error. No previous version was overwritten.

## Verification

Verified the stored hashes of 1,940 raw files and checked that each saved version points to the selected Markdown URL. Applying the stored diff to temporary copies of the prior page bodies reproduced all 798 updated bodies byte for byte.

Collection stops before wiki ingestion.
