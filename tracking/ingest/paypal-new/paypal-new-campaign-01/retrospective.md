# PayPal portal P01 compared with Braintree B48

The live wiki now has 52 curated portal entries and one direct checkout directory. The [PayPal index](../../../../wiki/paypal-index.md) routes to both the December 26 and July 15 captures. All 106 assisted checks passed. The complete run took 19.9% less time and processed 21.2% fewer inputs per minute. Installation finished 2m 53s earlier than B48 for 31 fewer inputs. Input throughput through installation fell 28.2%. This run handled 179,732 raw words across both versions, compared with 76,901 in B48.

## Observed results

| Live measurement | [Original B48](../../braintree/braintree-campaign-48/retrospective.md) | [P01](metrics.json) |
| --- | ---: | ---: |
| Guides and direct routes | 80 curated + 4 direct | 52 curated + 1 direct |
| Current and earlier raw words | 76,901 + 0 | 90,190 + 89,542 |
| Classification | 3m 39s | 3m 26s |
| Drafting and full review | 13m 31s | 8m 18s |
| First grouped review | 1m 48s | 3m 56s |
| Grouped review through installation | 5m 48s | 8m 31s |
| Group rechecks | 5 | 19 |
| Activation to installation | 23m 46s | 20m 53s |
| Inputs per minute through installation | 3.53 | 2.54 |
| Activation to close | 29m 34s | 23m 41s |
| Inputs per minute through close | 2.84 | 2.24 |
| Approved sources per minute through close | 2.71 | 2.20 |
| Time with no active role before installation | 3m 18s | 3m 48s |
| Time with no active role per input before installation | 2.35s | 4.30s |
| No active role during merge through installation | 3m 10s | 2m 52s |
| Time with no active role through close | 6m 06s | 3m 57s |
| Median draft to review dispatch | 7.7 ms | 7.4 ms |
| First source approval | 64/80 (80.0%) | 40/52 (76.9%) |
| Final source approvals | 80/80 | 52/52 |
| Fixed audits | 3/3 | 3/3 |
| Verified quote locations | 392 | 260 |
| Assisted route and detail checks | 168/168 | 106/106 |
| Query audit duration | 3m 00s | 2m 39s |
| Questions per audit minute | 55.9 | 39.9 |
| Full suite and validation | 5m 42s | 2m 22s |

[Activation to close](monitor.md) includes corrections and verification. Preparation before activation and reporting after close are excluded for both runs. Retrieval and validation overlapped. One input means one canonical guide, even when two versions were read. The word counts measure unique primary evidence volume, excluding repeated reads and related files. This is a comparison across different providers and content mixes. It cannot isolate a causal speedup from any one rule.

## Coordinator and review

Time with no active role is an observable proxy for coordinator work and waiting. It includes local validation, launcher recovery and other delays. It does not measure CPU time or include work performed concurrently with active calls. Before installation it rose from 197.7s to 228.1s. Within the merge window it fell from 189.6s to 172.4s. The drafting and full-review stage processed 6.26 approved sources per minute, up from 5.92. Group review through installation took 46.7% longer. The extra time with no model active was concentrated in classification and rerouting. The scope of the new developer topic needed a security clarification.

- **Related evidence.** Each of the 12 groups received both dated captures, its [supporting files](support.json), a scope check against approved captions and relevant historical or repository guidance. Two groups independently caught the difference between the embedded app name and the Merchant selection. The web SDK review caught discrepancies between the portal examples and the pinned npm packages.
- **Early corrections.** The coordinator preserved first-pass inputs and prepared private changes as groups finished. Eight groups produced 19 reports about 18 distinct issues. The gap between the first pass and rechecks was 77.8s, compared with 153.2s for B48. The [schedule](merge-review/schedule.json) times automatic proposal recording separately. Manual editing overlap was not independently timed, so no estimated saving is deducted.
- **Largest ready review first.** All 31 actual admissions matched prompt size priority. The first two were the web SDK and vault reviews. The shared ceiling fell from ten to eight after a launcher diagnostic. [Recovery](monitor.md) accounts for the five exact retries and two completed responses used solely to request changes. Initial grouped review took 236.3s including that recovery. The first corrections affected all 12 groups. Three later issues required seven more rechecks. Five approvals could be reused unchanged. Final approval to installation took 7.7s.

**Next improvement.** Before raising concurrency, replay the 31 review orders with more specific dependency records. Preserve all direct evidence and recheck changes to any relevant passage, route or shared claim. Reuse a decision only if all of its reviewed inputs are still identical. Test against the 18 initial issues and three follow-ups before changing the live rule. Keep startup diagnostics separate from agent actions and genuine failed calls.

## Knowledge checks

The [first-pass reconciliation and follow-ups](merge-review/reconciliation.json) link each finding to its evidence and disposition. The final review covers all 12 assembled groups. The fixed audits covered guides 1, 7 and 33. Representative changes include the merchant provisioning callback, Fastlane authentication order, differing Pay Upon Invoice terms and separate Agent Ready routes for ChatGPT and Google.

The [question audit](query-audit.md) used 53 fixed route questions and 53 fixed detail questions, including two direct lookups. Reviewers received the verified paths, installed excerpts and complete dated evidence. This measures assisted retrieval on the assigned guides. It does not estimate blind search accuracy or prove the absence of defects. A supported statement that the guide omits a requested detail counts as a correct answer. For example, guide 14 gives onboarding recommendations without specifying a returning buyer’s switching control. Guide 50 describes login protections without defining an API secret rotation policy. The auditors also confirmed that guides 44 and 45 keep the inconsistent checkout instructions and the malformed webhook allowlist visible.

[Scoped validation](validation.json) found no issue in 66 typed files. Separate structural and hash checks covered the full installation. The repository still had the same 11 pre-existing wiki findings and six GitHub registry test failures across 943 tests. [Verification](verification.json) includes quote locations, admission limits, reciprocal links, evidence ownership and the raw-only boundary. The [B48 control](control.json) retained all 1,911 file hashes.
