# Stripe raw recollection results

**COMPLETE — collection only, uncommitted and unpushed.**

| Outcome | Pages |
|---|---:|
| New (no identified prior for the exact URL identity) | 4265 |
| Changed | 512 |
| Unchanged | 4 |
| Failed | 0 |
| Unattempted | 0 |
| Selected union total | 4781 |

Discovery: 469 llms+sitemap overlap, 1 llms-only, 4311 sitemap-only; 11 external entries excluded. All 57 discovered meaningful UI/platform query variants preserve separate canonical identities. English requests use `Accept-Language: en-US,en;q=0.9`.

All 686 baseline raw files are byte-identical. 4777 new dated immutable snapshots were accepted after body validation and exact content comparison. Per-attempt body/header/hash evidence, unchanged outcomes, prior paths and changed-body diffs are retained. Inventory and terminal outcome URL sets match exactly; all captured-body and accepted-raw hashes passed.

The first sample unexpectedly returned Japanese and was rejected/quarantined before bulk; the corrected English sample passed all existing discovery groups, an API-reference probe, a query-variant probe and five unchanged replays. 382 valid retained captures initially rejected by overly narrow Markdown checks were accepted only after tested validation corrections; their original outcomes remain preserved. No extra network fetch was needed for those corrections.

Historical caveats: 127 older files represent 126 known URL identities absent from the captured current discovery union; all remain retained, without inferring deprecation or endpoint availability. 43 legacy identities were resolved from explicit captured URLs; 37 legacy files still lack unambiguous URL evidence and require review. No identity was guessed from a filename or title. The new/changed classification therefore applies to identified exact URL priors, not a claim that every historical legacy identity has been resolved.

No wiki source ingestion, provider account/payment operations, commit or push occurred. The collector is isolated to Stripe; its entry point is documented in `rules/psp/stripe.md`.

Evidence: [manifest](manifest.md), [close validation](close-validation.json), [summary](summary.json), [sample validation](sample-validation.json), [test report](implementation/test-report.md). 28 focused tests pass; the full 836-test suite retains four unrelated GitHub registry failures named in the test report.
