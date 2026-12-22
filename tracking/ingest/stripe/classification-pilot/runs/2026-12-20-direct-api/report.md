# Direct API lookup for 20 Stripe questions

20 December 2026 · [Query rules](../../../../../../rules/query-and-synthesis.md#direct-api-lookup) · [Paired answers and timings](comparison.csv) · [Saved comparison](../2026-12-20-raw-only/report.md)

**Direct lookup cut median latency from 42.0 to 20.8 seconds.** The independent evaluator accepted all 20 answers. Each question went to one complete, verified raw page. The ten API pages stayed raw-only. There was no new collection, ingestion or control run.

## Measured API results

| Metric | Original control, saved | Summary then raw, saved | Direct raw, new |
| --- | ---: | ---: | ---: |
| Answers passing all checks | 18/20 | 19/20 | **20/20** |
| Answers with supporting evidence | 20/20 | 20/20 | 20/20 |
| Median latency | 21.37 s | 42.04 s | **20.77 s** |
| 95th percentile | 26.32 s | 47.07 s | 25.51 s |
| Sum of 20 query times | 7m 26s | 13m 53s | **7m 01s** |
| Answering calls | 21 | 40 | 20 |
| Verified raw lookups | 1 | 20 | 20 |
| Input tokens, including cached tokens | 523,367 | 1,002,699 | 493,049 |
| Output tokens | 3,098 | 6,308 | 4,388 |

Direct lookup was faster on **20 of 20** paired questions versus summary then raw. It removed the first model call and reduced total query time by 49.5% and input tokens by 50.8%. Against the original control it was faster on 10 of 20 questions. Treat the 2.8% median difference from that control as comparable performance on this sample.

The new batch took **62.6 seconds of wall time** with eight slots. Grading took another 58.0 seconds. The sum of individual latencies represents the cost in time to a reader asking the questions sequentially. The saved runs interleaved other questions, so there is no comparable API-only batch wall time for them.

## What changed in the answers

- Both older runs identified the eligible accounts for bank-account deletion. The new answer also explained both restrictions and the replacement step. The earlier evaluator required these conditions even though a second question asked about them separately.
- The control left out details of client-side PaymentIntent retrieval. Both raw workflows explained the query-string requirement for the client secret and the limited response.
- No question lost a passing grade. All 61 new citations matched the exact text and location in the selected raw file. The model requested no further evidence.

A pass requires correctness, material qualifications and supporting citations. Fresh independent scoring used the previous rubric and complete dated evidence. The two baseline grades were reused. The earlier evaluator saw shuffled alternatives, while the new evaluator saw one anonymized answer per question. A one-answer gain could reflect response or grading variation. This test supports maintaining quality for well-identified references.

## Estimated effect on the larger workload

| Workload | Original control | Summary then raw | Direct raw |
| --- | ---: | ---: | ---: |
| Saved ingestion of 24 pages | 30m 45s | 22m 02s | 22m 02s |
| Sum of 48 query times | 18m 37s | 27m 28s | 20m 36s |
| Ingestion plus 48 sequential queries | 49m 22s | 49m 30s | **42m 38s** |
| Fully supported answers | 45/48 | 46/48 | **47/48** |

The direct column combines the new 20 lookups with the previous raw-only ingestion and its 28 unchanged non-API answers. This estimate saves 6m 44s, or 13.6%, against the original workflow. The six open ingestion audits remain open.

## Scope and next decision

Use direct lookup when the provider, resource, operation or object, and applicable snapshot uniquely identify a page. Keep the standard route for ambiguous requests, missing evidence, comparisons and broader integration questions. The pilot used the same 20 questions and public topic titles as before, with the 7 November 2026 time boundary. The reader received the complete verified document and no previous answers or scoring hints. The title and date were matched across the saved ten-entry index, then the URL, path and hash were checked against the pinned capture. No model call was needed for routing.

The eight [negative checks](guard-checks.json) rejected missing, ambiguous or inconsistent entries before reading them as evidence. The test did not benchmark resolving informal questions without supplied titles, searching the full catalog, or answering through the fallback route. Test those cases separately before assuming these results apply to all API questions.

[Summary](summary.json) · [New answers, citations and judgments](answers.jsonl) · [Saved API index](../2026-12-20-raw-only/rawB/api-index.json) · [Run settings and input hashes](protocol.json) · [Call measurements](model-calls.jsonl)

Run `python3 -B tracking/ingest/stripe/classification-pilot/verify_direct.py` from the repository root to verify the saved files, pairs, timing statistics and citations offline. This check reuses recorded semantic judgments.
