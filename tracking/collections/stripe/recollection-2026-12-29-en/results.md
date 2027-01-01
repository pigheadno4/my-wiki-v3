# Stripe raw refresh · December 29, 2026

**5,030 of 5,030 English pages passed collection checks.** The refresh added 2,877 dated snapshots. The totals include the 6 previously verified samples.

| Outcome | Pages |
| --- | ---: |
| New | 294 |
| Changed | 2,583 |
| Unchanged | 2,153 |
| Failed | 0 |
| Unattempted | 0 |

[New and changed pages](manifest.md) · [Every URL and result](review.csv) · [File hashes](accepted-files.jsonl) · [Validation](validation.json)

## Catalog coverage

The [reconciled inventory](inventory.json) contains 486 pages in both catalogs, 2 only in the Markdown index and 4,542 only in the sitemap. Compared with the previous collection, [the catalog comparison](discovery-changes.json) shows 294 additions and 45 absent page URLs. All [older snapshots for absent URLs](unlisted.json) are retained. A catalog omission alone does not establish retirement.

The [Markdown index](discovery/llms/attempt-1.body) and [sitemap](discovery/sitemap/attempt-1.body) yielded 75 distinct URLs with query parameters. Each fetch used the full query string. The inventory also records 11 excluded links. The [legacy review](legacy-identity-resolution.json) preserves earlier URL evidence. Older files with ambiguous identities remain separate. All revised pages were matched by exact canonical URL.

## What changed

Of 2,583 revisions, 483 match after normalizing just the example Stripe-Version header and cURL secret-key placeholder punctuation. The other 2,100 have further text differences. Both categories retain the complete captured text.

## Variant menus

The collection contains 383 variant menus across 369 distinct paths. Of the 75 URLs with query parameters, 14 returned menus identical to their parent pages. These menus point to the integration guides. Two more query URLs, the iOS and Android mobile quickstarts, returned the same combined guide as their parent page.

The [menu links](variant-links.csv) point to 1,401 distinct same-page variants. The catalogs included 59 of those targets. All 59 returned Markdown beyond a menu. The [remaining 1,342 linked URLs](variant-coverage.json) fall outside the two catalogs and were recorded without a separate fetch. The comparison preserves exact query strings.

## Response checks

The [first download pass](fetch-pass-summary.json) recorded a timeout on Dashboard Basics. A retry returned the full article. The [recovery record](recovery-results.json) preserves both attempts. The final counts include the recovered page once.

The [48-byte Llama Run export](screen-review.json) contains a heading and a sentence describing an interactive page. The Markdown contains no interactive content.

[Matching response bodies](same-body.json) record 19 additional URLs whose bytes matched a different URL. Each retains its canonical identity.

## Verification

All 5,463 files recorded before collection retained their SHA-256 hashes. The [page results](page-results.json) cover every selected URL exactly once. The response captures, stored files and previous versions were checked against their hashes. Each new or revised snapshot preserves the response bytes after the provenance header. All 2,583 unified diffs reproduced the corresponding normalized article text.

The collector joined the last removed and added lines in some comparisons after trimming the final newline. I rebuilt [the 295 affected diffs](patch-repairs.json) and kept the original patches alongside them. The raw snapshots are unchanged by this repair.

This round covers collection and file checks only. No wiki ingestion, commit or push was performed.
