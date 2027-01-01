# Braintree recovery · 2026-12-26

**116 new documents** were added to [raw/braintree](../../../../../raw/braintree/). The collection now contains **2,114 distinct document URLs** across 2,176 dated snapshots. No previous snapshot was overwritten. [Browse the new documents](documents.md) or [inspect file hashes](files.jsonl).

| Source | New documents |
| --- | ---: |
| HTML converted to Markdown for previously failed SDK links | 98 |
| Hosted Fields tutorial converted from HTML | 1 |
| Official PayPal GraphQL integration guides | 9 |
| Official FX overview and reference at their new URLs | 2 |
| Official FX integration guides across six server SDKs | 6 |

## Reconciliation

| Original scope | Before | After | Remaining |
| --- | ---: | ---: | ---: |
| [Catalog entries](catalog.csv) | 729 / 792 | 744 / 792 | 48 |
| [Published SDK links](sdk-coverage.csv) | 1,515 / 1,619 | 1,613 / 1,619 | 6 |

The catalog gained two direct articles and 13 entries covered through their SDKs. JavaScript v3 setup also appears in the SDK list. The counts overlap. The 17 linked documents retain their own identities and sit outside the original denominators.

The [remaining URL list](remaining.csv) distinguishes missing pages, moved resources, sections and tools. Four SDK links returned 404 and two had no article body. The original HTTP fields in the coverage ledgers describe the Markdown requests. The [attempts](../../runs/2026-12-26T083704250349Z/attempts.jsonl) also show the HTML requests, rejection reasons, article hashes, field counts and code hashes.

## Verification

The collector replayed the [investigation](../../investigations/2026-12-26T081224381499Z-html/README.md) against the saved responses. Every conversion matched the reviewed body after removing the preview banner. The 99 converted documents preserve 828 field rows, 35 tables and 266 examples, including 66 from alternate tabs. Each has an HTML fallback header. The 17 official Markdown bodies match the publisher's response bytes. PayPal's two FX directory spellings share the on-disk `fxaaS` directory and retain their original URLs.

A live browser check of [JavaScript v3 setup](../../../../../raw/braintree/docs/guides/client-sdk/setup/javascript/v3-2026-12-26.md) matched the hashes of all seven examples. The repeat import returned 116 unchanged files. No wiki ingestion or publication was performed.

[Round data](manifest.json) · [Run summary](../../runs/2026-12-26T083704250349Z/summary.json) · [Original collection](../2026-12-26T075725083060Z/manifest.md)
