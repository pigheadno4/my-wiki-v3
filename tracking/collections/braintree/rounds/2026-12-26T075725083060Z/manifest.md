# Braintree raw collection · 2026-12-26

The full refresh verified **1,998 distinct Markdown documents**. It covered **729 of 792** selected catalog entries and accepted **1,515 of 1,619** links from 260 SDK menus. The [63 unresolved catalog entries and 104 unusable SDK links](gaps.md) overlap. Every request reached an HTTP result.

## Files

| Result | Documents |
| --- | ---: |
| New URL | 1,201 |
| Changed body, saved as a new dated version | 61 |
| Unchanged, existing snapshot reused | 736 |
| **Total** | **1,998** |

The comparison starts immediately after the [five-page sample](../../smoke-2026-12-26.md). All 797 then-existing document URLs returned usable Markdown. All 798 previous Markdown files remain intact, including the 13 snapshots written during the sample. The [raw directory](../../../../../raw/braintree/) now holds 2,060 Markdown snapshots across all dates.

The [file manifest](files.jsonl) lists every URL, result, raw path and hash. The [changed document list](changed.md) links the 61 pairs of snapshots. [Body patches](changes.diff) exclude local provenance headers. Each patch reproduced the exact downloaded content when applied to a temporary copy of the previous body.

## Catalog coverage

| Section | Selected | Direct | Recovered through SDK pages | Unresolved |
| --- | ---: | ---: | ---: | ---: |
| Documentation | 482 | 177 | 248 | 57 |
| Articles | 241 | 238 | 0 | 3 |
| GraphQL | 27 | 24 | 0 | 3 |
| In-person | 42 | 42 | 0 | 0 |
| **Total** | **792** | **481** | **248** | **63** |

A recovered entry has at least one valid SDK document. The [catalog ledger](catalog.csv) shows how many menu entries succeeded per parent. The live [llms.txt](../../../../../raw/braintree/_discovery/2026-12-26T051137838613Z/llms.txt) and [sitemap](../../../../../raw/braintree/_discovery/2026-12-26T051137838613Z/sitemap.xml) matched the sample snapshots byte for byte. The [inventory](../../inventories/2026-12-26T051137838613Z/inventory.json) contained 457 entries in both catalogs, 115 from llms.txt alone, and 224 from the sitemap alone. Four literal `$` placeholders were excluded from the sitemap group.

Compared with the [September run](../../runs/2026-09-16T141159449597Z/summary.json), 21 previously unresolved URLs now have valid documents. [Six new 3D Secure URLs replaced six earlier entries](catalog-changes.json). Every previously successful catalog entry remained covered.

## SDK coverage

| Group | SDK | Listed | Valid | HTTP 404 | Heading or empty list |
| --- | --- | ---: | ---: | ---: | ---: |
| Server | Java | 201 | 188 | 2 | 11 |
| Server | Microsoft .NET | 201 | 188 | 2 | 11 |
| Server | Node.js | 201 | 188 | 2 | 11 |
| Server | PHP | 201 | 188 | 2 | 11 |
| Server | Python | 201 | 188 | 2 | 11 |
| Server | Ruby | 201 | 188 | 2 | 11 |
| Current | Android v5 | 59 | 58 | 0 | 1 |
| Current | iOS v7 | 59 | 56 | 3 | 0 |
| Current | JavaScript v3 | 59 | 45 | 14 | 0 |
| Pre-release | JavaScript v4 | 59 | 57 | 2 | 0 |
| Previous | Android v4 | 59 | 59 | 0 | 0 |
| Previous | iOS v6 | 59 | 58 | 1 | 0 |
| Previous | JavaScript v2 | 59 | 54 | 4 | 1 |
| **Total** | | **1,619** | **1,515** | **36** | **68** |

The [SDK ledger](sdk-coverage.csv) records the specific menu, version, release group, Markdown URL, result and raw file. The [nonce creation reference](../../../../../raw/braintree/docs/reference/request/payment-method-nonce/create/) yielded all six server languages. The [PayPal overview](../../../../../raw/braintree/docs/guides/paypal/overview/) yielded all seven client versions, including JavaScript v4. An accepted page can explain that an SDK lacks a feature.

- The collector checked 474 unqualified documentation pages. Of those, 254 provided 1,580 menu links, and 170 had valid base Markdown without an SDK menu. The 50 remaining parent lookups are recorded in the original [summary](../../runs/2026-12-26T075725083060Z/summary.json).
- Five missing parent pages had working selectors on previously verified SDK URLs. They supplied another 32 links. The combined 1,612 links yielded 1,509 documents.
- A permanent redirect from the old PayPal App Switch iOS page led to a new canonical menu under `paypal/features/app-switch`. The [separate check](../../runs/2026-12-26T075725083060Z/relocated-sdk.jsonl) accepted six of its seven links under their own URLs. JavaScript v4 returned 404.
- Three additional SDK documents were validated outside menus. Fastlane client-side had an exact Ruby redirect with matching canonical URL and a prior Node.js path. The original App Switch iOS v7 Markdown was still available at its own URL.
- One successful SDK URL also appeared directly in the catalog. Removing that overlap gives 481 direct documents plus 1,515 from menus plus three individually confirmed SDK documents minus one duplicate.

## Verification and scope

The [collector](../../../../../scripts/fetch_braintree.py) ran in full mode against hash-checked, staged HTTP responses. A temporary run produced identical ledgers before the repository write. [Transport records](transport.jsonl) cover 3,029 distinct request URLs and 61 separate retries on 58 URLs. HTML supplied routing information only. All 1,998 stored document bodies matched the downloaded bytes. All 838 pre-existing Braintree raw and tracking files retained their original hashes.

The main [target results](../../runs/2026-12-26T075725083060Z/results.jsonl) cover 1,992 distinct documents before the six additional App Switch documents. The [attempt log](../../runs/2026-12-26T075725083060Z/attempts.jsonl) includes 103 unusable menu routes and 127 failed historical probes. The [failure ledger](failures.jsonl) distinguishes those probes, the full set of unusable menu URLs and unresolved catalog entries. The [machine-readable manifest](manifest.json) contains totals and evidence hashes.

This round collected raw documentation only. No wiki ingestion or publication was performed.
