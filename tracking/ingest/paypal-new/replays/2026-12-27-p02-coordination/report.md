# PayPal P02 correction and evidence replay

**The replay preserved all 48 reports and cut review input by 15.6% versus the preceding replay.** A schedule with half of the pre-reconciliation interval available for early work projects 18m 12s through installation, 37 seconds faster than live P02. With no overlap, installation remains near 18m 50s. The records do not identify how much editing time can move earlier.

The [PayPal rules](../../../../../rules/psp/paypal-new-ingest.md) now require private correction preparation during every pass and a complete, reversible display of repeated evidence. The [coordinator helper](../../../../../scripts/paypal_review_preparation.py) cannot approve or install any page. This replay used saved judgments and made no model calls, collection requests or wiki edits. P03 remains unopened.

## Timing comparison

| Measure | [Live P02](../../paypal-new-campaign-02/retrospective.md) | [Previous replay](../2026-12-27-p02-review/report.md) | Shorter inputs, no overlap | Both changes, 50% assumption |
| --- | ---: | ---: | ---: | ---: |
| Through installation | 18m 49.8s | 18m 53.3s | 18m 50.5s | 18m 12.4s |
| Guides per minute through installation | 2.55 | 2.54 | 2.55 | 2.64 |
| Merge checks through installation | 511.7s | 515.2s | 512.5s | 474.4s |
| Time without a call before installation | 193.3s | 193.3s | 193.3s | 155.2s |
| Of that, during merge and installation | 183.9s | 183.9s | 183.9s | 145.8s |
| Through close, including the original test stall | 26m 56.4s | 26m 59.8s | 26m 57.1s | 26m 19.0s |
| Initial reviews and follow-ups | 11 + 20 | 11 + 20 | 11 + 20 | 11 + 20 |
| Occupied reviewer time | 1,809.7s | 1,809.7s | 1,809.7s | 1,809.7s |
| Serialized review input, decimal MB | 20.13 | 24.24 | 20.45 | 20.45 |

Only the first column is an observed campaign. All estimates keep the measured service duration of each review, the fallback from ten jobs to eight, six retries, audit, approval barriers and single-writer close. The [schedule](schedule.json) reorders the full inputs by their new UTF-8 sizes. Fewer bytes receive no assumed service-time credit. The projection keeps the original gaps between admissions by rank and the recorded delays from release to a validated finding. Time without a call includes waits and local work. It excludes work completed concurrently with reviewers.

### How much time could move earlier?

P02 already recorded proposals during review. The change prepares the affected readers, route changes, pinned passages and possible edits as each complete report arrives. It keeps the original and staged pages immutable. The coordinator waits for the full pass, rechecks every input and resolves overlaps before sending any correction.

The three gaps between passes totaled 176.2s. The window from each pass ending to its reconciliation event totaled 132.5s. We preserved the remaining 43.7s for subsequent handoffs and preparation. The [timing model](results.json) varies the share of the 132.5s that could be spent on individual page preparation. It assigns equal time per affected page within a pass. The recorded events do not measure that distribution.

| Share available to move | Work completed concurrently | Through installation | Change vs live | Time without a call before installation |
| ---: | ---: | ---: | ---: | ---: |
| 0% | 0.0s | 18m 50.5s | +0.8s | 193.3s |
| 25% | 19.0s | 18m 31.5s | −18.3s | 174.2s |
| 50% | 38.1s | 18m 12.4s | −37.3s | 155.2s |
| 75% | 57.1s | 17m 53.4s | −56.4s | 136.2s |

The simulated coordinator processes pages in arrival order while reviewers are active, excluding launch and decision-recording intervals. Missing inputs, partial work and pages challenged by another group earn no credit. In the 50% case the first pass saves 32.5s and the first correction saves 5.6s. The last payouts report arrives too late to overlap. Preparing early with the previous evidence format alone would give 18m 18.4s under the same assumption.

The earlier replay also modeled three potential approvals one pass sooner. Holding that assumption constant reduces the new volume to 18.93 MB from 22.45 MB and reviewer time to 1,689.0s. It leaves the finish time unchanged because payouts is still running. None of those approvals is assumed in the primary comparison.

## Evidence and local overhead

We reconstructed all 31 original prompts and matched their saved hashes and sizes. We then matched each previous supplement before changing how dated evidence appears. The [order inventory](orders.json) keeps the identities of all inputs. The same portal guide's two captures may share a printed line only if it is identical, with separate line numbers for both dates. Reviewers receive both complete readings, including changed lines, tables and warnings. Cross-review caching saves local computation only.

- The 48 distinct pairs appeared 280 times. There were 232 local cache hits. For 42 guides the paired display was smaller and used 253 times. The other 27 appearances kept separate copies.
- The shorter inputs saved 3,791,721 bytes against the previous replay with all checks. They still exceed the original live volume by 1.6% because that run lacked the extra evidence and comparison prompts.
- [Seven alternating local runs](local.json) measured median preparation at 531.5 ms before and 680.9 ms after, including input checks, comparisons, full rendering and hashing. The added cost was 149.4 ms across the batch. Preparing the report records and checking their passages took 17.5 ms within the updated total. These are local timings on warm data. If performed entirely in series, the incremental work adds about 0.15s to the schedule comparison. The test does not measure how long the coordinator needs to decide wording.

## Knowledge quality

The [48-case ledger](../2026-12-27-p02-review/cases.md) and [current correction records](corrections.json) cover 38 first-pass reports and 10 follow-ups, including repeated findings from different readers. The checks verified 305 cited ranges on the version reviewed. Fifteen concept comparisons raised initial warnings, four more located later issues and four missing-evidence reports remained blocked. The other 25 relied on independent review. No judgment was transferred to a changed prompt.

- Both the PUT response and dispute liability reports arrived from multiple groups. The queue preserved every report and flagged both affected pages for reconciliation. Only two proposals could be previewed as exact single-site replacements. Neither preview alone reproduced its full next approved page.
- Reversing each of 44 repairs invalidated the affected receipt. All 26 missing or stale attachment tests remained blocked. All 96 tests that removed a line or changed content from a paired capture also failed closed.
- The original 48 approved sources, 239 quote locations, three audits, 11 final group approvals, 63 installed hashes and 96 assisted route and detail answers were verified. These are saved results. Fresh reviewer interpretation of the paired display and unaided search accuracy remain unmeasured.

## Verification and next decision

Run `python3 -B tracking/ingest/paypal-new/replays/2026-12-27-p02-coordination/replay.py` from the repository root. The default [verifier](replay.py) compares deterministic results without writing. The optional `--record` refreshes only this replay's results and local measurements. The previous replay and 1,338-file P02 archive remain pinned. The verifier uses their historical rules in a temporary view. Two newer Adyen entries appeared in the shared log during this replay. The exact P02 log was reconstructed by its heading and verified against the original installed hash. Both newer entries remain untouched.

[Validation](validation.json) passed for all 61 typed pages and 20 PayPal tests. The full suite rose from 955 to 963 tests with the same six existing GitHub registry failures. All 11 pre-existing wiki findings matched.

**Recommendation for P03.** Keep both changes and the existing independent reviews. Record actual start, stop, discarded and accepted preparation time per page. Track reviewer requests for separate copies and any dated citation errors. Those measurements will show how much of the projected saving is real.
