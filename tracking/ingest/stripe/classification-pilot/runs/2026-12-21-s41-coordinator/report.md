# Stripe S41 coordinator replay

21 December 2026 · [Recorded results](results.json) · [Original S41 run](../../../stripe-campaign-41/report.md) · [Coordinator rules](../../../../../../rules/ingest.md#staged-merge-preparation-and-review)

**All 98 proposed pages match the approved S41 wiki byte for byte.** The new checks blocked all four historical merge defects. Ten shared slots and the new review rules give an estimated **23m 04s** for a fresh run with S41's workload. S42 remains queued.

## Speed

| Workload | Independent merge calls | Merge time | Total time |
| --- | ---: | ---: | ---: |
| Original S41, observed | 61 | 4m 02s | 26m 07s |
| Prepare all 48 final groups correctly on the first pass, projected | 48 | 1m 52s | 23m 58s |
| Also apply deterministic checks to eligible groups, projected | 21 | 58s | 23m 04s |

The selective review estimate saves **3m 03s** overall, or **11.7%**. It reduces time in the merge phase by **75.9%**. The former review had 37, 23 and 1 calls in successive waves, with 59.69 seconds between waves. The projections use the recorded duration of each retained final review, the saved group order and a ten-slot queue. They replace only the original merge interval. They assume no new corrections and unchanged service times. They give no credit for preparing destinations earlier or reducing initial setup, handoffs or validation. S42 has a different workload.

**Actual offline replay took 1.83 seconds** including reading the archived results, running the defect checks and validating the proposed output. It issued zero model calls. The Python assembly benchmark, timed separately over 21 alternating pairs after warm-up, had median times of 7.15 ms for reconstructed multi-pass assembly and 6.10 ms for a single pass. Most potential savings come from avoiding repeat model reviews and delays between review rounds. The benchmark covers only loaded inputs, assembly and navigation checks.

## Knowledge quality

| Check | Result |
| --- | --- |
| Original evidence and decisions | 100 raw hashes, 100 independently reviewed classifications and 53 approved drafts checked |
| Evidence ownership | 53 factual contributions on 51 source pages, 47 navigation-only captures, zero open |
| Rebuilt pages | 71 source pages, 23 concepts, two catalogs and two logs all match |
| Navigation | All 100 variant entries across 37 selectors on 20 pages match, with 97 distinct missing URLs preserved |
| Existing quality evidence | All six fixed audits and all 48 final merge decisions verified against their original inputs |
| Corrected controls | No unexpected flags across the 27 destinations with raw navigation |

The quality comparison checks preservation of the reviewed knowledge, citations, qualifications and retrieval routes. It reuses the original 200 triage answers. No new query answers or quality grades were generated.

## Historical defects

The replay reconstructed the raw-link-only and variant-only passes from approved S41 inputs. It ran the new checks first. Each rejected page then matched the [historical reviewer record](../../../stripe-campaign-41/source-generation/promotion/independent-merge-audit.json) by SHA-256. The four rejected pages and nine superseded approvals were accounted for. Final page hashes serve as a separate equivalence check.

| Rejected page | What the new checks caught | Corrected page |
| --- | --- | --- |
| Checkout subscriptions | Six selector links lacked variant details, collection gaps and the historical qualification | Pass |
| Dashboard payment methods | Two selectors lacked their Full page and Embedded form targets and collection status | Pass |
| Save during payment | Two selectors omitted the missing UI targets and the distinction between the collected embedded selector and its destinations | Pass |
| Checkout discounts | The no-cost order link lost one-time scope. The promotions link lost the distinction between subscription trials and upsells and payment-mode discounts | Pass |

A separate set of **324 isolated negative tests** blocked 100 wrong labels, 100 wrong query strings, 100 wrong collection statuses, 20 missing selector qualifications, two missing scope captions and two missing caption inputs. The last two checks withhold the captions entirely and derive the required payment scopes from the earlier triage answers.

S41 predates structured scope fields. The [saved coordinator inputs](coordinator-input.json) preserve the two approved captions, reviewed concept introductions and editorial text. The legacy parser recognizes explicit S41 payment-scope instructions. These regression tests cover known failures. They do not measure how reliably free-form text reveals a new qualification. Future rounds require explicit reviewed scope fields and independent review on uncertainty.

## Review policy and boundaries

- Keep independent semantic checks on 13 concept groups and eight combined source groups. All original first reviews and fixed audits remain required.
- Check 20 navigation-only destinations, ten existing concepts receiving only approved reciprocal links, and one catalog/log group mechanically. Four of the 20 navigation destinations already had deterministic checks in S41. The other 27 mechanical groups replace final independent calls.
- Invalidate affected dependencies on changes to scope, factual content, ownership, baseline or evidence. Keep a separate navigation fingerprint. Recheck the entire final plan before promotion.
- The replay used a temporary overlay. It made no collection, wiki, campaign, commit or publication changes. The S41 authorization ends before S42.

## Verification

All 14 Stripe routing and merge tests and 29 pilot tests passed. The 854-test repository suite retained the six GitHub registry failures recorded in the [S41 results](../../../stripe-campaign-41/source-generation/promotion/results.json). The global validator reported the same 11 pre-existing findings. All 6,563 live Markdown files and 182 original S41 artifacts retained their hashes. The progress checkpoint still lists S42 as queued.

## Reproduce

From the repository root at the S41 checkpoint, run the following command.

```sh
python3 -B tracking/ingest/stripe/classification-pilot/runs/2026-12-21-s41-coordinator/replay.py
```

The recorded run used the 61 verified pre-S41 files via `--before`. For reproduction without those backups, [the reverse edits](before-edits.json) remove additions from the exact S41 checkpoint and restore only prior text. Every reconstructed input must match the pre-S41 digest. A second run using this method matched all recorded results apart from machine-dependent timings. The executable stops on drift. It prints JSON and writes no campaign state.
