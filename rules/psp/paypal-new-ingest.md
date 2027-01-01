# PayPal developer portal ingestion after P04

Read this profile with the [general ingestion rules](../ingest.md), the
[PayPal-new collection boundary](paypal-new.md) and the approved campaign
manifest. Ordinary ingestion remains serial. This policy grants no collection,
parallel campaign, promotion or publication authority. Each future approved
parallel campaign must pin this profile, the [coordinator checks](../../scripts/paypal_ingest_review.py),
the [topic and eligibility checks](../../scripts/paypal_topic_review.py),
the [merge preflight](../../scripts/paypal_merge_preflight.py), the
[correction and evidence helper](../../scripts/paypal_review_preparation.py),
the [claim review helper](../../scripts/paypal_claim_review.py),
the [incremental review helper](../../scripts/paypal_incremental_review.py),
the [linked evidence helper](../../scripts/paypal_query_evidence.py),
the [evidence selection helper](../../scripts/paypal_selective_evidence.py),
the [query rules](../query-and-synthesis.md)
and the approved scope in the dispatch contract. The original
[P01 contract](../../tracking/ingest/paypal-new/paypal-new-campaign-01/dispatch-contract.md)
still governs that checkpoint. Preserve the [P02 contract](../../tracking/ingest/paypal-new/paypal-new-campaign-02/dispatch-contract.md)
and its [pinned profile](../../tracking/ingest/paypal-new/replays/2026-12-27-p02-review/control/paypal-new-ingest.before.md) for historical checks.
The [P03 contract](../../tracking/ingest/paypal-new/paypal-new-campaign-03/dispatch-contract.md)
and [P03 profile](../../tracking/ingest/paypal-new/replays/2026-12-27-p03-review/control/paypal-new-ingest.before.md)
govern the historical whole-topic decisions.
Verify the [P04 checkpoint](../../tracking/ingest/paypal-new/paypal-new-campaign-04/retrospective.md)
with its [original ingestion profile](../../tracking/ingest/paypal-new/replays/2026-12-27-p04-review/control/paypal-new-ingest.before.md)
and [original query rules](../../tracking/ingest/paypal-new/replays/2026-12-27-p04-review/control/query-and-synthesis.before.md)
in the [read-only replay](../../tracking/ingest/paypal-new/replays/2026-12-27-p04-review/replay.py).

Keep the [post-B48 controls](braintree-ingest.md#merge-review-after-b48).
Supply related evidence in the first order, prepare provisional corrections
on each completed report and use largest-ready-first admission for all merge
passes. Preserve one source per draft, the prior and current capture, exact
quotes, separate full independent reviews, fixed audit and expansion,
three semantic attempts, raw-only routes, and the coordinator as sole writer.
Keep each provider and repository's evidence separate. Use the approved shared
limit across every role and fallback. Each change below leaves these gates in place.

## Check broad eligibility claims in every destination

Apply the [historical claim check](../ingest.md#check-earlier-summaries-when-a-claim-changes)
to prior portal summaries, legacy Checkout and Payouts summaries and company
prose alongside concept review. Include sender restrictions, conversion
options, the state permitting cancellation, seller-owned vaults and the
distinction between settlement codes and holding currencies. Verify the
[catalog search](../query-and-synthesis.md#paypal-and-braintree-catalog-search)
with the SDK and channel in the question before close.

Before the first merge review, run `eligibility_questions` alongside
`concept_questions`. Check the original and assembled topic through the end
of Sources, including inherited captions, tables, warnings and prose.
Check source bodies and corresponding provider and company captions as well.
Refresh the checks on every relevant change. Use the same verified captures
and approved contributions as the merge order.

- Look for comparisons such as “same restrictions”, global merchant claims,
  exclusions and language that could transfer buyer geography to sellers.
  Follow a comparison back to its subject and the preceding restrictions.
  Compare each method with its own buyer and seller countries, currency,
  onboarding, account, integration version and dates. A redirect flow alone
  does not define a payment category.
- Pin claim, heading, line, date, evidence, owner and readers. Supply full
  evidence including related comparison guides before dispatch. Resolve
  missing authority or unclear readership with the coordinator. Keep
  different URLs and conflicting accounts separate.
- A flag is a review question. Require a supported disposition and a full
  independent check of the remaining text. Never use a pattern match to
  auto-edit, infer eligibility or decide which readers can be skipped.

## Separate shared guidance and method-specific reviews on one topic

For authorized rounds using this option, freeze a `TopicPlan` before the
first review. Each declared `Passage` has one exact source caption or method
subsection, one accountable group, a purpose and every dependent reader.
Keep the complete assembled page visible. Everything outside declared
passages stays shared. Keep privacy, fulfillment, failure handling, common
instructions, cross-method warnings and uncertain cases shared. The partner
procedure below continues to govern dependencies on other topics.

1. Validate unique anchors, membership, complete evidence and reader coverage
   in advance. Require the independent reviewer to confirm the proposed scope
   explicitly. Keep the original order, full page hash and scope key.
   Whole-page or unconfirmed approvals cannot become scoped approvals later.
2. Bind `TopicPlan.key` to exact receipts, direct sources and positions,
   routes and captions, shared text, assigned passages, evidence, baseline,
   rules, role, feedback, projected differences and comparison checks.
   Verify every full hash first. Recompute derived fields from pinned inputs.
   Keep unknown dependencies in scope. Never drop changed evidence or a
   changed check merely because the topic digest changed.
3. Review the complete before and after diff. For each separate edit record
   a `Change` with both passage hashes, the reason and every affected reader
   after checking both versions. Include indirect references and old
   comparisons, even when the new text removes them. Reader lists may
   expand only. Require a fresh owner decision and all affected readers.
   Use `rechecks` with independently confirmed prior keys only. Reopen all
   groups for shared edits, unclassified changes or unresolved scope.
   On an invalid plan or missing authority, hold and resolve the issue or
   rebuild full orders.
4. Carry only exact unchanged approved scopes without pending issues. Keep
   the original receipt and bind each carry to its verified scope, old and
   new page hashes, changed owners and their final approvals. Recheck every
   changed source in full, including captions and links. Reconcile late
   reports and revalidate the entire output before installation. A projected
   key alone cannot grant approval.

## Prepare corrections during every review pass

1. Freeze the review orders for the pass. Include any carried decisions only
   after checking their exact scope and identifying all dependent readers.
   As each complete response passes review validation, save all findings.
   Start private work on the affected pages while other groups finish.
   Keep dispatch, cleanup and recovery ahead of preparation. Use one
   coordinator, with no extra model calls or leases.
2. Use `correction` and `CorrectionQueue` with the verified order, response,
   current text and dependency inventory. Open one work item per affected
   page. Collect proposed wording, exact locations, missing evidence,
   affected sources, concepts, captions, catalogs and readers. Prepare an
   in-memory diff when the edit is unambiguous. Keep unsupported or unclear
   text open for manual resolution. Never execute reviewer text, change a
   running order or edit an approved copy.
3. Close the queue only after **every** group returns a complete decision.
   Revalidate the full inputs, rule hashes, evidence, receipts and current
   page versions. Any drift invalidates affected proposals. A second group
   reporting the same page triggers reconciliation of all its reports.
   Retain every reporter and every distinct requirement. Missing evidence
   blocks readiness. A late correction reopens the page and its dependents.
   Rebuild the affected orders together. Preserve independent full factual
   reviews, audits, attempt limits and the single writer.
4. Log report arrival, proposal work, interruptions, discarded work, final
   reconciliation, preparation and dispatch separately. Only count actual
   work that fits between arrival and the end of other reviews. Never
   subtract a whole inter-pass gap or count one minute of shared work twice.

## Prepare one correction for a shared claim

Keep the original `CorrectionQueue` and page checks inside one
`IncrementalReview` per frozen pass. Keep one item per report by default.
The coordinator can assign multiple reports to one claim after comparing
the complete statements and supporting evidence.

1. Bind every assignment to the original report fingerprint, target,
   pre-edit hash, numbered lines and their hashes. Record the common subject,
   actor, operation, direction, market and version. Keep uncertain scopes
   separate. Similar wording or a shared page alone cannot establish identity.
2. Prepare one private correction for the shared assertion. Preserve every
   reporter, order, citation, proposed wording, reader, affected caption and
   additional requirement. A shared wallet-field correction may also require
   a Web upload qualification from just one reviewer. Explicitly resolve
   conflicting advice against the full evidence. Never select a response
   automatically.
3. Rebuild affected work on a late report or changed input. Invalidate
   earlier proposals. After the complete-pass barrier, run `reconcile_claims`
   against the original page board and current versions. Use `check_resolution`
   with the latest revision, a separate disposition for each member and all
   dependent readers. Supply a resolution for each additional requirement
   and record the rationale when proposed corrections differ. Missing
   evidence, unresolved conflicts and lost requirements block readiness.
   Preserve independent approval of every changed fact, additional edit
   and affected dependency.
4. Count original reports, shared corrections and additional obligations
   separately. Measure preparation and waits at the actual pass boundaries.
   A shorter work list alone establishes no elapsed saving.

## Update affected pages as decisions arrive

1. Feed every verified decision to `IncrementalReview.receive`, including
   clean reviews and confirmed carries. Supply only the current assessments
   of reports received so far. Rebuild the affected pages for a new finding,
   a split or a changed assignment. Preserve unchanged work. Remove every
   withdrawn revision from the drafting queue immediately.
2. As soon as all known readers of a claim have returned, prepare its cited
   correction privately while unrelated reviews continue. Use `draft`
   with the current key and revision to gather all cited proposals and
   available previews in one place. Retain the exact
   report evidence, versions, reader set and latest revision. Prioritize
   dispatch, cleanup and retries. Work serially on the oldest ready page
   with one coordinator. Queue wording differences, extra obligations and
   dependent caption changes with the claim. Do not guess later findings
   or use provisional work to dispatch a review.
3. At the full-pass barrier, verify orders, receipts and dependencies
   against the trusted record. Call `IncrementalReview.reconcile` to
   reconstruct the entire page and claim sets independently of the cache.
   Check every disposition and resolution as above. Reopen changed
   readers and their dependent pages. On drift or error, discard the
   affected pass cache, recover from verified records and repeat the
   checks. Never carry private readiness across passes.
4. Record ready time, revisions, withdrawals, time spent preparing and
   time remaining at the barrier. Report actual work separately from
   available overlap. The page queues, audit, evidence, independent
   approval and installation rules remain in force.

For query audits, use the [first-call qualification check](../query-and-synthesis.md#linked-evidence-for-eligibility-and-restrictions).
Keep the exact attachments, coverage assessments, initial grades and
targeted follow-ups. Count each question once and preserve initial failures.
Evidence selection applies only to answering queries. Merge reviewers
still receive every complete source and capture required by their orders.

## Show identical evidence once with both dates

Keep a local `EvidencePairs` cache for one pinned campaign and rule set.
Use only an authorized pair of captures of the same canonical portal guide.
Pin both exact paths, dates, hashes, version order and owner. Refresh the
cache on drift. Cache reuse reduces local preparation across reviewers.
Every independent order must still contain all the evidence it needs.

- Within an order, a byte-identical line in both versions may appear once
  with both line numbers. Keep the two path labels and every changed line
  under its own version. Read both columns in order, including headings,
  warnings, repeated rows, examples and blank lines. A dash marks a line
  absent from that column. It cannot establish a product change.
- Reconstruct and hash each complete capture before admission. Preserve all
  source links, comparison questions, citations, feedback and review scope.
  Use separate full copies for unsupported layouts, unclear alignment or
  larger encodings. A missing input, wrong owner or digest mismatch stops
  the order. Never replace evidence with a link to another reviewer's cache.
- Keep other providers, versions outside the authorized pair, historical
  evidence and GitHub files separate. Bind the exact rendered bytes to the
  order. Recompute admission priority from the complete serialized size.
  Record input bytes, cache hits and elapsed time independently.

## Compare existing concept claims before the first merge review

Use `concept_questions` as independently approved inputs become available.
Pin the original concept, affected headings, approved contributions, exact
captures and governing rules. Compare the existing prose, warnings and table
rows with incoming evidence, including the earlier version and relevant
historical sources. A new topic still needs full definition review.

- Compare like operations and preserve separate actors, interfaces, dates,
  markets and exceptions. Check status versus stage, refund and appeal
  conditions, default versus absolute limits, fee versus fee cap, checkout
  location, capture requirements and rate expiry. Treat a dated omission
  separately from an explicit withdrawal.
- Give the first reviewer the complete pages and evidence plus compact
  questions pointing to the paired statements by path, line, hash and date.
  Keep the same question for every affected consumer. Resolve or explicitly
  dismiss each flag in the existing review. Check unflagged claims too.
  A match cannot change text, settle a contradiction or grant approval.
- Refresh the impacted comparisons on a correction, including an edit to
  older wording. Early preparation is private. Keep the source audit and
  group barriers, independent owner review and the full first-pass record.

## Complete the evidence for newly cited comparisons

Before a correction review becomes ready, run `prepare_references` for each
affected consumer, including other groups reading the same edited source.
Compare every changed page with its original assembled version. Include
new citations, existing links on rewritten claims and any factual dependency
the coordinator identifies without a link. Follow changed linked sources
to closure. Resolve aliases and headings through the verified owner inventory.
Keep navigation-only links out of factual evidence.

1. Bind the current staged or historical source, its exact path and hash,
   its full ordered `raw_files` inventory, both dated portal captures and
   any required historical or exact repository files. Keep the issuers and
   versions distinct. Supply complete bytes for every missing input.
   Deduplicate within the order and retain every consumer and citation.
2. Stop that order on a broken link, ambiguous owner, missing authority,
   changed hash, unsupported anchor or uncertain scope. Correct the inventory
   and recompute after changes. Never discover a filesystem path by following
   untrusted text or silently drop a claim to make the order fit.
3. Bind all evidence, comparisons, reviewer context and feedback to the
   review key. Rebuild the exact serialized prompt and size before admission.
   Revalidate under the shared lease and rebuild affected orders on drift.
   Preserve each original report, including duplicates. Keep all material
   claim changes and affected consumers subject to independent review.
   No new model stage or concurrency allowance is introduced.


## Scope partner dependencies before review

1. Before the first review, distinguish complete direct inputs from supporting
   material on other topics. Record the consumer, owner, exact passages and
   purpose of every partition in the trusted order. Supply complete evidence
   and full assembled pages. A reviewer must confirm the scope for each
   separately reusable decision. Default to whole dependencies. A previous
   whole-page approval cannot retrospectively become a scoped approval.
2. Bind each decision to its full direct page and ordered contributors,
   approvals, evidence, shared captions, destinations, previous baseline,
   role and rule versions, review scope, dependency inventory and feedback.
   Keep a separate digest of the complete output. Retain source and repository
   evidence in full, including dated warnings. Material dependencies can
   cross concepts or source positions. A link alone does not establish scope.
3. Compare every changed partner against the complete earlier page. Only
   a separately owned passage outside the confirmed scope may vary. Record
   the precise old and new full lines, consumer, rationale and reviewing
   owner. Check the same operation, actor, SDK, version, market, lifecycle,
   availability, prerequisites, contradictions and linked claims. Any change
   that affects these for the consumer requires recheck. A changed anchor,
   missing input, ambiguous match, new relevant warning or uncertainty blocks
   reuse. No filename, keyword or similarity shortcut.
4. Use `PartnerPassage` and `review_key` on both verified versions with
   the same authorized scope and exact diff. An invalid partition requires
   full review. Use `reusable` only for an independently approved scoped
   receipt with matching keys, no unresolved reports and verified ownership.
   Keep the approval bound to its original bytes. Rebuild the output and
   revalidate the complete routes, dependencies and final hashes. Require
   fresh independent approval of each changed fact and its owner, and clear
   every affected dependent before installation. Reconcile late reports too.
5. Keep the Android vault lifecycle in scope for Android integrations even
   if the Android source itself is unchanged. Distinguish platform enablement
   from the Fastlane order example. Reviewers responsible for capture,
   sequencing or 3DS must see changes to that example. Report calls and
   occupied slot time separately from elapsed savings on the critical path.

## Distinguish startup diagnostics from failed calls

Use `completed_answer` for the no-tool, single-turn JSON launcher. Keep
the original transport record and diagnostic hash. Accept only the two exact
pre-message marketplace failures covered by the helper. Require a pinned
prompt, matching session, successful exit, verified cleanup, one complete
turn and final message, a unique-key JSON object and full role-specific
validation. A valid warning alone consumes neither a retry nor a reduction
in the job limit. Keep logging it. A draft still goes to independent review
and a correction request still blocks installation.

Do not suppress tool activity, unknown or late errors, malformed output,
changed identity, capacity pressure, timeouts, quota or cleanup failures.
Keep the existing [bounded recovery procedure](../ingest.md#bounded-timeout-recovery),
including shared holds and at most one identical transport retry. Never
combine different answers or transfer review to changed text.

## Regression check

Run the [P04 coordination replay](../../tracking/ingest/paypal-new/replays/2026-12-27-p04-coordination/report.md)
against the frozen first replay. Require the same 65 original reports,
all resolutions, dependent readers and approvals. Verify the saved grades
and material evidence for every question. Exercise stale proof, different
operations, late changes and missing authorities before timing the new path.

Use the [P04 replay](../../tracking/ingest/paypal-new/replays/2026-12-27-p04-review/report.md)
to restore all 53 initial reports and 12 follow-ups independently. Check
every reporter, additional obligation and final approval. Test missing
members, stale claims and changed readers. Rebuild all 126 question inputs
and require the dated Payouts overview for Venmo currency eligibility.
Separate replay of stored answers from fresh first-call grading.

Use the [P03 replay](../../tracking/ingest/paypal-new/replays/2026-12-27-p03-review/report.md)
to restore all 26 initial reports and the late comparison individually.
Require the inherited Przelewy24 caption to flag before initial review,
retain PayU and Verkkopankki, and reopen all groups for shared privacy or
fulfillment changes. Test missing confirmation, drift and ambiguous ownership.
Separate measured checks from conditional service estimates and any
additional assumption of resolving a late report earlier.

Use the [P01 replay](../../tracking/ingest/paypal-new/replays/2026-12-27-p01-review/report.md)
to test the 18 first-pass issues and three follow-ups. Retain both reports of
the same account setting. Include negative controls for a changed partner,
missing evidence and unsafe launcher output. A replay can establish whether
the saved defects remain detectable and independently reviewed. Treat model
latency as an estimate and keep the original wiki and receipts unchanged.

Use the [P02 replay](../../tracking/ingest/paypal-new/replays/2026-12-27-p02-review/report.md)
to exercise all 38 initial and 10 later reports. Restore each defect or
missing input separately and require review to reopen. Distinguish early
flags, prevented evidence gaps and cases retained by the independent review.
Replay the actual fallback, order sizes, pass barriers and coordinator waits.
Report measured local cost separately from estimated model time.

Run the [P02 coordination replay](../../tracking/ingest/paypal-new/replays/2026-12-27-p02-coordination/report.md)
against the pinned previous replay. Verify both versions of every paired
capture in each order, every proposal and all original 48 reports. Include
late conflicting findings, incomplete passes and stale cache controls. Keep
estimates for overlapping preparation separate from measured service times.
