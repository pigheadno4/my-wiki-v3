# PSP: Stripe — collection profile

> Used with [psp-collection.md](../psp-collection.md) and `scripts/psp_config.toml`. Historical catalog-union design restored on 2026-09-15 from the “Collect PayPal new docs” task (019f5498-f600-7472-b942-8b290fbb127b). **The approved policy below exceeds current script support; restoring it does not implement or run collection.**

## Docs collection

| Field | Value |
| --- | --- |
| Doc host | `docs.stripe.com` |
| Discovery inputs | `https://docs.stripe.com/llms.txt` and `https://docs.stripe.com/sitemap.xml` |
| Full corpus | Not used by this policy; availability was last checked in the older 2026-06-02 profile |
| `.md` rule | Append `.md` to any doc URL, e.g. `https://docs.stripe.com/payments/quickstart.md` |
| Raw filename | `raw/stripe-<slug>-YYYY-MM-DD.md` |

Notes:
- `llms.txt` opens with a Stripe-authored instruction header (about checking npm/pip for the latest SDK version) before the `## Docs` link list — skip the header, parse the link list.
- Sections include Payments, Checkout, Payment Methods, Link, Billing, Elements, Connect, Issuing, Radar, Terminal, Tax, Invoicing, Identity, Financial Connections, and Treasury. Discover current sections dynamically; do not hard-code historical page counts. `--section` is not implemented in the current script.

## Approved discovery and collection policy

1. Fetch and preserve both discovery inputs. If the sitemap is an index, follow its in-scope child sitemaps. A failed input means incomplete discovery, not an empty successful catalog.
2. Resolve links and select English canonical documentation on `docs.stripe.com`. Normalize page versus `.md` identity, remove fragments, and deduplicate while retaining original URLs and discovery memberships. Do not silently collapse meaningful query variants; unresolved identities must be reported for review.
3. Form the **union** of in-scope llms and sitemap pages. Report overlap, llms-only, sitemap-only, and excluded entries. Unlike the PayPal-new audit-only sitemap policy, Stripe's approved policy includes in-scope sitemap-only documentation targets.
4. Save the reconciled inventory before fetching bodies. Derive each Markdown fetch URL by appending `.md` once. Do not treat sitemap assets, external links, or non-English variants as documentation targets.
5. Fetch and validate each selected page before accepting raw. Reject HTML shells, empty/error pages, and unrelated redirects even if HTTP status is 200. Record failures rather than saving them as documentation.
6. Compare content with the prior raw version. Unchanged content creates no new snapshot; new or changed content creates a dated immutable raw file. Preserve all prior versions and never overwrite an accepted file.
7. Record per-page outcomes, fetch/canonical URLs, local raw paths, and failures. Reconcile selected targets against successful, unchanged, and failed outcomes before reporting coverage. Collection stops before ingestion.

This restores the discovery policy only. Existing flat Stripe raw paths remain unchanged; no directory migration, new framework, or full collection is authorized by this document update.

## Current implementation boundary

- The Stripe-only `scripts/fetch_stripe.py` implements the union policy without changing other PSP collectors. Use `discover`, then `sample`, then `collect`, each with `--run tracking/collections/stripe/<unique-run-id>`. Discovery must complete before body fetching. Review the actual sample outcomes, English-language bodies, unchanged replay and failure evidence; the coordinator records `sample-validation.json` with `status: PASS` only after those checks. Bulk collection refuses to run without that evidence and still requires the collection approval above.
- Requests explicitly select English with `Accept-Language: en-US,en;q=0.9`. Known UI/platform query variants retain separate identities and fetch URLs; unknown query identities remain recorded for review. Per-attempt response bodies and safe headers, immutable dated raw, per-page outcomes, and content diffs are retained beneath the run. Preserve legacy raw with missing or ambiguous URL evidence for review rather than guessing identities from filenames. Collection never authorizes ingestion or publication.
- `python scripts/fetch_psp.py stripe` currently reads only the configured `llms.txt`, extracting absolute links already ending in `.md`. It does **not** implement the sitemap union or the complete validation/reporting policy above.
- Supported scoping options are `--source`, `--limit`, and `--dry-run`; `--from`, `--section`, and `--urls` are not implemented in this script.
- A successful legacy-script run proves only its selected llms targets were attempted, not full union coverage. Inspect its error list and discovery results separately from its exit code.
- Implement and validate the missing policy before claiming full Stripe documentation coverage. First verify a small sample from overlap, llms-only, and sitemap-only groups that actually exist, including unchanged detection and failure reporting; obtain approval before full collection. Do not refactor unrelated PSP collectors.

## Historical classification pilot

**Approved for the [isolated replay](../../docs/superpowers/plans/2026-12-20-stripe-classification-pilot.md) only.**
The [approved workflow](../../tracking/ingest/stripe/remaining-ingestion/workflow.proposed.md)
still governs S10–S49. This section neither activates the replay nor changes collection,
ordinary ingest, GitHub ingestion or live query and lint rules.

Classify the capture separately from the work owed on an existing wiki page.
Use the [shared dispositions](../ingest.md#selective-ingest-routing-boundary).
Apply the following tests in order.

1. **Verify identity and prior work.** Match the provider, canonical URL, language, version,
   platform and meaningful query variants. Pin raw bytes and the collector's full body
   comparison. Missing or conflicting identity stays open. Reuse an unchanged result only
   when its reviewed disposition, policy, targets and coverage still match and no correction,
   approved promotion or unresolved conflict is pending. Record the reuse and its evidence.
2. **Route the designated REST references directly to raw.** In the
   [24-capture manifest](../../tracking/ingest/stripe/classification-pilot/manifest.proposed.json)
   this means exactly the ten canonical `https://docs.stripe.com/api/` entries in S10
   and S12, including the PaymentIntent object. Verify the URL, variant and SHA-256.
   Generate a navigation index with title, API family, operation, section lines, date,
   path, URL and hash. Keep any example methods and versions labeled as examples.
   Record `raw_reference` and `needs_summary=false` and stop before model dispatch.
   No semantic triage, per-endpoint draft, wiki edits, or source review for these ten.
   Verify every index entry mechanically. A deletion, state transition or unique
   contract can get a review flag without overriding the route. Stripe.js, overview
   and integration guides remain separate. Reject scope drift before dispatch.
3. **Compare refreshes with the last accepted matching version.** Retain both snapshots
   and the complete diff, including deletions, prose, tables and examples. Ignore only
   verified collector metadata or presentation changes that preserve meaning. Escalate
   changes to requirements, defaults, enum meanings, scope, actor, errors, limits, retries,
   idempotency, lifecycle, destructive effects, eligibility, migration or deprecation.
   For raw-only entries, unchanged bodies need no fresh ingestion. Keep meaningful
   changes in a review queue with affected existing sources and the diff. Do not
   automatically generate an endpoint summary. Ambiguous comparisons require review.
   Never infer feature removal from a guide
   becoming an index. Check prior factual attachments and outstanding corrections separately.
4. **Separate directories from overviews.** A variant index with only a title,
   non-substantive introduction and verified link list can go directly to navigation
   (`raw_reference`). Preserve each exact query variant. Record unmatched targets as
   open collection gaps without marking their content covered or fetching them.
   An overview that repeats existing guidance needs a verified covering route.
   Extra prose, a table, a recommendation, a limitation or uncertain coverage triggers
   `semantic_triage`. A unique durable fact or material retrieval gap needs `source_required`.
   Apply the [overview coverage check](#overview-coverage-check) even when the
   page has a short title and its URL omits the word “overview”.
5. **Use [direct API lookup](../query-and-synthesis.md#direct-api-lookup).** For
   one unambiguous REST operation or object in the [pilot index](../../tracking/ingest/stripe/classification-pilot/runs/2026-12-20-raw-only/rawB/api-index.json),
   verify the dated capture and answer from its full raw in one pass. This index
   covers only ten references from 7 November 2026. Use the standard query route
   for broader or ambiguous questions and unresolved gaps. Flag contradictions
   for review and retain prior dated guidance.

For every route retain the reason, evidence hashes, covering target or gap and next action.
Pure navigation adds no factual claim, `raw_files` entry or `Raw Sources` citation. A query
using raw for facts still reads it completely. Preserve the full read, independent review,
audit and merge requirements for semantic work. Count skipped drafting separately from
completed source work. Any uncertainty falls back to full review or stays open.

### Four concurrent sources in the Stripe replay

For the same [24 pinned captures](../../tracking/ingest/stripe/classification-pilot/manifest.proposed.json),
use [parallel source drafting and review](../ingest.md#parallel-source-drafting-and-review)
in disposable historical copies. Allow up to **four active source jobs** with
different source paths. Keep the existing eight-slot ceiling across workers,
reviewers and auditors. A job uses one slot at a time. The reviewer follows
its own worker. Use one coordinator for serial merges and validation after
all reviews. Shared concept suggestions can proceed against the same immutable
snapshot and are merged once per target.

Run fresh verification, classification, drafting, review, auditing and close.
Keep the ten REST references raw-only. Retain all four refresh checks, the
three independent semantic audit selections and expansion on a partial or
failure. Check every API entry mechanically. Compare against the saved
original and single-source runs. Use direct API lookup on the same 20 REST
questions and standard retrieval on the other 28. Keep the live S10–S49
workflow, GitHub ingestion and publication unchanged.

### Second Stripe concurrency pilot

Only for the [second 24 captures](../../tracking/ingest/stripe/classification-pilot/runs/2026-12-20-holdout/manifest.json)
and [48 questions](../../tracking/ingest/stripe/classification-pilot/runs/2026-12-20-holdout/retrieval-checks.md).
Reuse the [recorded four-job results](../../tracking/ingest/stripe/classification-pilot/runs/2026-12-20-holdout/report.md)
unchanged. Use three separate disposable replays with the same historical
snapshots, model, effort, evidence, independent full review, retry limits and
audit selection. Verify the ten S10 and S12 REST entries against this second
manifest and keep them raw-only. Never pass them to ingestion workers.

| Run | Active sources at most | When drafting may start |
| --- | ---: | --- |
| Six | 6 | After the classification audit |
| Eight | 8 | After the classification audit |
| Eight with pipeline | 8 | On an independently approved route with a safe reservation |

Run one configuration at a time. Share eight model calls across classification,
drafting, independent reviews and audits. Follow the [pipeline safeguards](../ingest.md#parallel-source-drafting-and-review).
Keep the original priority for classification. Use free capacity for provisional
work. Check the four refreshes and the same standard, largest and ordinary
cases as the baseline. Apply the frozen source sample formula to eligible jobs
in manifest order, independent of completion order. Expand on partial or failed
audits. A single coordinator validates and closes each copy after all reviews.

Ask all 48 questions afresh per copy, with the same order, eight-reader limit,
20 direct verified REST lookups and 28 standard searches. Shuffle anonymized
new answers for independent grading against the same evidence and rubric.
Preserve the original grades. Report actual concurrency, wall time, overlap,
retries, open work, model usage, query latency and per-question outcomes.
Record the original four-job run's shared capacity when interpreting results.
This approval excludes live changes, collection, GitHub ingestion and publication.

### Overview coverage check

For the follow-up, run only the eight-slot pipeline on the second sample.
Reuse the [staged eight results](../../tracking/ingest/stripe/classification-pilot/runs/2026-12-20-concurrency/report.md)
including its grades. Keep the same captures, historical snapshots, reader
order, audit selection, retry limits and raw-only API scope. Apply the
[formal action check](../query-and-synthesis.md#formal-actions-and-money-movement)
to fresh answers. Keep unresolved cases visible and exclude them from writes.

1. Check the opening prose before the link lists on product landing pages.
   For a multi-party process, distinguish the event that prompts action, who
   performs the formal step, its immediate effect and each subsequent transfer
   or fee. Keep guidance on where and how to respond discoverable.
2. Read the best matching historical source in full before claiming equivalent
   coverage. A heading, a related link or a downstream outcome alone cannot
   establish the sequence. For consequential claims require a located passage
   for each covered step. Where the existing source skips or conflates steps,
   route the overview to `source_required`. Prefer a dated addition to a
   matching lifecycle source when the scopes fit. Preserve earlier statements
   and explicitly clarify shorthand. A separate subject can use a new source.
3. Give the worker and independent reviewer the exact available concept and
   source slugs. A link inside an excerpt does not add a candidate. When only
   an adjacent concept fits, label the reciprocal link as related navigation.
   Keep process facts on the reviewed source. If no relevant route exists,
   leave the gap open. Return the valid choices and earlier review findings
   on a retry. Never silently substitute a destination.

## Stripe source routing

Follow the [destination check](../ingest.md#check-the-destination-before-drafting)
after classification and before a source reservation. This applies to
existing campaigns and future pilots within their authorized scope. Keep
frozen replay inputs and the standing campaign's serial drafting limit.

- Use `stripe-api-keys` for `/keys`, its children and `/keys-best-practices`.
  `stripe-api-tokens` covers single-use tokens. Route the Partner Ecosystem
  and its tracks under `/partners` to `stripe-partners`. A Terminal-specific
  implementation can still belong under Terminal. Check the definition in
  each case and return any mismatch to the coordinator.
- Run `python3 scripts/stripe_ingest_routing.py ROUND.json PROPOSALS.json`
  on a single round with pinned `jobs`. Supply an object keyed by job ID
  with `disposition`, `concept` and `target` (source slug or `new`).
  Preserve its JSON alongside the decisions. The tool screens factual
  attachments for an exact URL, matching normalized heading, or at least
  40 common six-word sequences covering 60% of the distinct sequences in
  either capture combined. It also catches same-day parallel guides.
  Raw-reference jobs stay out of the source queue.
- Resolve every flagged proposal against the full relevant evidence. Record
  the selected owner, rejected alternatives and reason. A match alone never
  establishes a redirect. Reuse a matching guide with a dated update and
  keep all prior evidence. Retain separate URLs, platform and integration
  selectors, legacy alternatives and differing preview scopes when they
  change the answer. Distinguish the general selector from each exact query.
  Recheck the target hash before merging. Record conflicts on both pages.
- Use the reviewer's concrete findings to classify the affected fields.
  `retry_action` in the routing tool distinguishes a stale evidence pin,
  a destination issue and an ordinary content correction. Resolve any
  destination issue first, even when the review also requests wording fixes.
  Existing full-read, approval and audit requirements still apply.

### Live Stripe Apps selectors

Use the [tested procedure](../../tracking/ingest/stripe/classification-pilot/runs/2026-12-22-s44-deterministic/report.md)
in S45 and in future rounds that adopt this rule. This grants no additional
round authority. Run the [extractor](../../scripts/stripe_ingest_selectors.py)
against the full pinned capture and dated collection before triage. Only
Stripe Apps component SDK indexes and app example authentication indexes
qualify. Require the exact collector identity, title, purpose line, notice,
ordered labels and same-document query URLs. Check a unique, pinned parent
and topic. Front-end examples belong with the UI guide, back-end examples
with the server guide and full-stack examples with the Apps overview that
spans both. Keep implementation links with their actual collection status.

For a match, build the two answers, three to five located verbatim quotes,
scope caption, destination and all variant identities mechanically. Retain
the candidate and extractor version. Send it with the complete numbered
capture and parent evidence to one independent full reviewer. Require
explicit approval of purpose-only scope, both answers and each link. Check
for access, dates, limits, errors, lifecycle, migration, defaults and other
substantive rules even in a single line. Never infer behavior from an
uncollected body. Only approved navigation avoids a source draft.

Send all other shapes and any uncertain meaning through the full semantic
worker and independent reviewer. This includes a deprecated product with
an index. Preserve the variants alongside factual guidance. Retain any
rejected candidate and count the attempt toward the existing limit. Resolve
disputed ownership before retry and keep identity or evidence mismatches
open until reconciled. Keep the fixed audits and expansion rules. Report
eligible pages, escalations and timings separately from whole-round speed.

### Stripe round preflight

Before dispatching roles for an approved Stripe round, run these two checks
with the [startup helper](../../scripts/stripe_ingest_preflight.py). Record
the timings, outcomes and recovery in the round evidence. Include them in
coordinator elapsed time. Neither check authorizes a new round.

1. **Check the local launcher once.** From the same execution environment,
   run `python3 scripts/stripe_ingest_preflight.py launcher --cwd NEUTRAL`
   with the role directory and actual binary. One disposable local server
   must initialize and exit cleanly within ten seconds. It receives no
   evidence or model prompt. On failure keep the queue closed, diagnose the
   local problem and repeat the check after recovery. Never send all workers
   to retry the same startup failure. On success use the authorized limits
   and fallback rules. The handshake says nothing about remote capacity or
   authentication. Keep the ordinary service checks. Offline replays reuse
   the probe record and require no live launcher.
2. **Screen the existing Stripe index.** Save the JSON from
   `python3 scripts/stripe_ingest_preflight.py scan` at startup. It records
   the index hash and every repeated whole-page source destination with line
   numbers. Labels do not distinguish destinations. Preserve section routes.
   Match the scan to proposed owners during routing and run
   `python3 scripts/stripe_ingest_preflight.py check SCAN.json ROUTES.json`
   against every frozen target, including navigation parents and reroutes.
   Refresh on index drift. Keep unrelated repeats visible and outside the
   edit scope. Resolve affected repeats before committing to the merge plan.
   The coordinator may prepare a reviewed repair in staging while other
   jobs continue. Preserve dated evidence, verify any replacement heading
   and repeat both commands with `--index STAGED_INDEX` before merge review.
   Block unresolved affected routes. Retain
   the final link, count, duplicate and baseline checks at installation.

The [S45 scheduling replay](../../tracking/ingest/stripe/classification-pilot/runs/2026-12-22-s45-concurrency/report.md)
uses only saved evidence. Compare the same 93 factual destinations at eight
and ten slots in manifest order. Preserve independent reviews, correction
chains, transport failures and audit samples. Report fixed limits separately
from ten with fallback to eight. Keep measured local work separate from
projected model time and report any unchanged coordinator intervals explicitly.
No fresh generation, changes to S45 evidence, wiki writes or S46 execution.

### Stripe coordinator and merge checks

Follow [staged merge preparation and review](../ingest.md#staged-merge-preparation-and-review)
within the approved round. The S41 replay is read-only and reuses the historical
decisions. The standing campaign still requires serial drafting unless the user
separately approves a round-specific exception.

For approved parallel Stripe rounds apply [the shared scheduling rules](../ingest.md#scheduling-an-approved-parallel-round)
with [the Stripe scheduler](../../scripts/stripe_ingest_scheduler.py).
S43, S44 and S45 each have separate approval for ten shared calls and ten distinct concurrent
source destinations, with fallback to eight. Keep classification and its
audit ahead of drafting. Keep one writer and stop after local validation.
Use one admission directory across all roles. Check service errors every
two seconds. For these rounds allow 100 seconds per first call, or 180 seconds for
prompts of at least 128 KiB. A transient failure permits one retry on the
same order with the previous 390-second ceiling. On a quota signal pause
immediately. Restore ten after recovery only at an idle audited boundary.
These are operational settings for S43 through S45. Stop S45 after validated
local promotion and before S46. Preserve the standing limits on
other rounds and the unchanged historical pilot inputs.

- For S44 and S45, run `navigation_parents` in the [routing helper](../../scripts/stripe_ingest_routing.py)
  when building each classification order. Supply the closest matching URL
  ancestor and any verified cross-directory UI overview. Check the actual
  subject, platform, version and heading. Preserve all tied candidates and
  resolve their ownership before the routing freeze. For a same-round owner
  verify its final disposition, exact source path and reciprocal links.
- Run `validate_wiki.check_text` before each draft review. Check the source
  and its concept insertion with planned destinations in the link index.
  Preserve unresolved dates, versions and conflicting guidance in words
  when a literal marker in a table would fail validation. Record early
  findings separately from later staging and merge findings.
- Before activating S44, replay the S43 Android directory against its
  pre-round parent and check all original S43 approved drafts as well as
  the corrected SDK guide. Preserve S43 receipts. Report observed timings
  separately from any hypothetical savings. End S44 at the local checkpoint.

- For each navigation entry, pin its raw hash, exact parent URL including query,
  destination page and any approved scope caption. Record every selector label
  and full target URL in document order, plus its status in the dated collection.
  Keep payment mode, platform, product and preview restrictions in the caption
  when they change which link a reader should follow. Have the triage reviewer
  approve these distinctions in the same pass. Preserve the reviewed wording
  separately from the generated Markdown.
- Render these details under `## Related raw API references` before merge
  review. Check each label, query string and status under its own parent.
  A captured selector can still point to uncollected variants. Missing
  destinations leave earlier guidance unverified and establish no behavior
  change or removal. Keep the raw navigation link out of factual attachments.
  Escalate mismatched inventory, ambiguous evidence or missing scope.
- Use [the Stripe merge checks](../../scripts/stripe_ingest_merge.py) for
  mechanical checks and dependency tracking. Compare the entire proposed
  change against the approved contributions. Preserve the independent review
  of combined facts, new topics, warnings and mixed factual edits. Verify
  affected targets again when a contributor moves. Keep distinct query
  variants even when bodies or headings match.
- The [S41 regression replay](../../tracking/ingest/stripe/classification-pilot/runs/2026-12-21-s41-coordinator/report.md)
  must detect the historical subscription, Dashboard, save-during-payment
  and discount defects before consulting final page hashes. Retain separate
  checks for each missing payment scope and for incorrect availability.

### Stripe overlap scheduling and conflict preparation

Use these two [coordinator helpers](../../scripts/stripe_ingest_coordinator.py)
in future explicitly approved parallel Stripe rounds. Keep both startup
checks, the original review scope and the authorized limit for the round.

1. [Share idle slots](../ingest.md#share-idle-classification-slots) with
   ready overlap and coverage reviews. Start with at most two concurrent
   comparisons. After all classifications have started, use
   `routing_allowance` at each completion to lend capacity. Reserve room
   for the larger of unfinished primary orders and the pending fixed audits.
   Give expansion, corrections and retries priority. Acquire each actual
   lease from the same `CallPool`. Stop admission on hold and respect
   fallback even while existing calls drain. No extra worker pool or
   provisional source jobs. Keep the index checks at the routing freeze.
2. [Prepare comparisons](../ingest.md#prepare-conflicting-claims-during-drafting)
   with `ConflictIndex` as approved factual drafts arrive. Pin the round
   rules and baselines. Retain the exact claims, evidence and destinations
   for each side. Check thresholds and units, rule versus example,
   alternative causes, territorial and device eligibility, preview status
   and guide-specific qualifications. Supplement the English patterns with
   independent review of the complete combined change, including any
   unrecognized topics. A conflict can cross topic boundaries. Keep
   potentially related pages in the review even when no pattern matches.
   Rebuild on changed inputs. Leave a disputed resolution open.

For the [offline S46 replay](../../tracking/ingest/stripe/classification-pilot/runs/2026-12-26-s46-coordinator/report.md),
use the saved 100 classifications, 73 approved contributions, 27 navigation
routes, 37 earlier-guide and coverage checks, six fixed audits and recorded
review decisions. Freeze the comparison results before consulting rejected
merges, patches or final pages. Check both sides of all six historical
issues, negative controls, approved amendments and all 104 final page hashes.
Keep measured local checks separate from estimated scheduling gains and
show the cost of any assumed reduction in rework. No fresh model calls,
collection, wiki or campaign edits, publication or S47 activation.

### Stripe completeness and provisional warnings

Use both checks for future explicitly approved parallel Stripe rounds.
Keep the startup checks, shared limit and fallback, fixed audits, full
expansion on a material partial or failure and independent merge review.
Include the [checks](../../scripts/stripe_ingest_checks.py) in the rule pins.

1. Follow [first-pass completeness](../ingest.md#first-pass-completeness).
   Send the same instruction to classification workers, drafters and their
   reviewers. For each attempted handoff run `check_claims` on the pinned
   raw and worker result before independent review. Record its findings
   with the order and attempt outside the receipt. Inspect claims about
   who acts for a connected account, all mandatory and conditionally
   requested states, and version or preview restrictions. The English
   patterns cover only a subset. Keep links to absent variants as navigation.
2. Use `ReviewIndex` in place of `ConflictIndex` for new preparations. It
   retains the existing comparisons. After each approved factual addition,
   replacement or withdrawal refresh `proposals()` and follow the
   [provisional warning procedure](../ingest.md#prepare-provisional-warnings).
   Compare manual payout estimates by speed. Preserve conditional access
   and overlapping bounds. Compare ACH payroll parameters by API object
   and exact field path across legacy, mixed and current implementations.
   Supply the proposal and both passages to the existing merge reviewer.
   Pin the last version and require an explicit disposition. Keep broader
   checks across topics even when no warning is proposed.

For the [S47 replay](../../tracking/ingest/stripe/classification-pilot/runs/2026-12-26-s47-completeness/report.md),
reuse the saved 100 classifications, 93 factual jobs, seven navigation
routes, all attempts, audits, reviews and timings. Freeze detections on
pre-correction inputs before grading. Require both S47 audit findings,
both merge findings and all six S46 merge findings with opposing evidence.
Test corrections, missing sides, changed dependencies and unrelated cases.
Separate measured local work, actual elapsed times and assumptions about
overlap. No new model calls, collection, live edits, publication or S48.

### Check existing concept statements during source review

For live parallel Stripe refreshes, apply this check before the first
combined topic review. It supplements the [earlier summary check](../ingest.md#check-earlier-summaries-when-a-claim-changes).

1. At routing freeze, pin the [concept comparison helper](../../scripts/stripe_concept_review.py),
   current concept, earlier and current captures, source owner and rule hashes.
   Search the topic body including headings, tables, warnings, captions and
   examples. Use operation aliases, distinctive field names and changed
   conditions. Include an earlier claim even if it has no source link or the
   governing passage is unchanged. Record the exact topic and evidence lines.
   A date, a deleted sentence or a keyword overlap alone cannot establish an error.
2. Give the worker and independent source reviewer the ranked excerpts with
   the full dated evidence. Ask whether following the existing instruction
   would change a decision. Compare who acts, prerequisites, limits and units,
   exceptions, versions, preview access and lifecycle outcomes. Check dates on
   historical text separately. Record the reviewer’s disposition in the existing
   reason or required changes. Identify any stale topic line, governing evidence
   and correction there. A correct source can pass with a topic finding.
   A wrong source or answer must return for correction and full review.
3. While other sources finish, the coordinator groups duplicate findings by
   topic and claim, checks both sides and prepares exact edits or dated
   qualifications privately. Include related guides where their conditions
   differ. Record justified retentions and unresolved evidence. Preserve
   earlier findings when resuming a batch and distinguish them from new ones.
   Recompute affected comparisons after any change in evidence, routing,
   rules, contributor or topic. Never apply a textual match automatically.
4. Before combined review, account for every finding and supply the revised
   page, original context, receipts and decisive evidence. Require independent
   semantic review of the whole combined change, including unflagged claims.
   Keep the fixed audits, expansion rule, retry limits and single writer.
   Report early findings and later misses separately. Compare actual and
   reused work separately, including time without an active call.

### Check the same decision across the whole topic

In approved parallel Stripe refreshes, run this check on each assembled
topic before its first combined review and after every correction. Pin the
[decision checks](../../scripts/stripe_decision_review.py) with the round
rules. Keep the earlier source check and all independent reviews.

1. For each changed instruction, list the decision a reader would make,
   the actor, operation, prerequisite, exception and outcome. Find every
   place that gives that instruction, including eligibility tables,
   examples, headings, lifecycle steps, warnings, entitlements, captions
   and links. Run `related_statements` against the frozen baseline and
   proposed page, passing the operation aliases from the comparison.
   Search by field names and synonyms as well as backlinks.
   Check the full page even when the ranked excerpts contain no matches.
2. Run `decision_findings` with the complete proposed page and its
   verified, version-specific evidence. In the same pass, check the other
   decisions independently. Can the reader act on this section alone?
   Information in a different section cannot qualify a conflicting action.
   Distinguish creation from update, activation from payment success,
   collected from saved addresses, current requirements from dated advice
   and a link to a summary from a link to the actual detail.
3. Give the independent reviewer the page, individual occurrences,
   linked passages and proposed dispositions. Record a correction,
   justified retention, dated conflict or open question for each affected
   instruction. Missing evidence remains open. The patterns are prompts
   for scrutiny. They cannot grant approval or edit text. Check every
   related occurrence again on the revised version, including unflagged
   text. Preserve full source review for any changed factual contribution.

### Dispatch each corrected topic when ready

Use [ReadyReviews](../../scripts/stripe_merge_queue.py) in the existing
single coordinator. Pin the helper. Apply the [shared merge gates](../ingest.md#staged-merge-preparation-and-review)
and the approved round's attempt limits, shared pool and fallback.

1. Process a return on receipt. Preserve the earlier decision, attempts
   and exact page. Prepare the correction privately. Wait for that
   destination's ordered contributors, linked dependencies, source and
   audit approvals, including any expansion. Resolve each finding and
   run the local page, evidence, heading, route and conflict checks.
2. Bind `revision` to the previous report, attempt, approved receipts,
   baselines, rules, dated evidence, route and audit records, dispositions
   and every output hash. Include attempts used before a resume. Submit
   immediately when verified. Call `take` on submission and each slot
   release. Use the existing `CallPool` lease for the full independent
   review through cleanup. Respect holds, urgent retries and shared
   destinations. Do not wait for unrelated corrections or another wave.
3. Rebuild the pins at dispatch and completion. Withdraw stale work
   and invalidate all dependent approvals on a changed input. Record
   return, preparation, verification, admission, wait, release and verdict
   times separately. Keep the complete final reconstruction and single
   installation gate after every group passes.

For the [S58 offline replay](../../tracking/ingest/stripe/replays/2026-12-29-s58/report.md)
use the original 100 sources, 200 answers, seven sampled pairs, full
revision chains, timing and recovery records. Score pre-correction
findings separately from archived decisions, then check the corrected
versions. Separate measured local work from scheduling estimates. This
replay authorizes no live work, publication or start of S59.

### Check each answer before first submission

For approved parallel Stripe refreshes, pin the [source checks](../../scripts/stripe_refresh_review.py)
and the [correction helper](../../scripts/stripe_correction_prep.py) with the round rules.
Keep the earlier source, topic and queue checks, full independent reviews,
audit selection and expansion, attempt limits and single writer.

1. Before drafting, verify the exact URL including query, current and
   previous dated captures, and any linked exception against the order.
   Send `FIRST_PASS` and `prepare_source` cues to both worker and reviewer
   with the complete evidence. Include changed and retained conditions.
   If an expected passage is missing, open the question for full review.
   Check unfamiliar routes and unflagged text with the same care.
2. Read each answer without its companion or chapter. For the task,
   check who may do what, to which object, via which channel, with what
   permission, trigger, exception and result. For the comparison, check
   each date separately, including retained limits, defaults, opt-outs
   and consequences. Distinguish examples from requirements, requests
   from outcomes and silence from a removed rule. Preserve uncertainty.
3. In the same drafting pass, run `source_findings` against the submitted
   fields and the exact evidence. Check the chapter, definition, caption,
   linked exception and supporting quotes separately, including quote
   indexes. Resolve or explain each prompt before independent review.
   Repeat on revised drafts. Record first-pass findings separately from
   subsequent reviewer returns. These prompts cannot approve, reject,
   edit a page or waive a review.

### Prepare evidence for corrections before review returns

1. Once a version is assembled and passes the existing gates, run
   `prepare` alongside its combined review. Index all occurrences of each
   decision across topics, linked pages and contributing chapters. Retain
   headings and exact witnesses once per decision and version. Bind them
   to the ordered approvals, rules, audits, routes, raw hashes, baselines,
   packet and output bytes. Keep preparation private and advisory.
2. On a return, verify the saved report and its digest against the exact
   review call. Rebuild `binding` from rechecked inputs before `attach`.
   Keep every request, group likely locations by decision and owner, and
   start checking corrections while unrelated reviews finish. Read the
   actual passages and search for other occurrences, including new or
   unmatched requests. Missing or ambiguous evidence stays open. Never
   infer a correction or a disposition from a ranking.
3. Drop stale preparation on any changed input. Rebuild for every
   revision and repeat affected source, answer and combined checks.
   Use the same `ReadyReviews` gates above at submission, dispatch and
   completion. Record preparation start and evidence-ready time separately
   from return, correction recorded, verification, wait and dispatch.
   Report overlapping work separately from time with no active call.

For the [S59 offline replay](../../tracking/ingest/stripe/replays/2026-12-29-s59/report.md),
use the frozen drafts, reports, answers and original schedule. Match
each requested change to pre-correction locations and dated evidence
before checking revised versions. Separate reused approvals, measured
local work and hypothetical wall time. This replay starts no live round.

### Test the draft handoff before dispatch

For approved parallel Stripe refreshes, pin the [review flow helper](../../scripts/stripe_review_flow.py)
with the active order and existing checks. After the launcher and route
checks, call `preflight` with the **same** `render_handoff` adapter the
coordinator will use for every full source review. Exercise both empty
and populated results through the two real checkers and exact review
formatter. Use disposable local inputs, no model calls. Record the
adapter hash, both probe digests, outcome and elapsed time. Fail closed
on any exception, dropped field or changed payload. Repeat after a
change to the order, adapter or checks, including on resume.

Keep the claim record under `claim_checks` and the standalone list under
`standalone_checks`. Send both even when empty, with the unmodified
receipt, answers and full pinned evidence. Preserve the original handoff
and check results per attempt. For a mechanical interruption, verify
the saved order, evidence, baseline, worker output and receipt again,
check for any completed or outstanding review and resume the missing
step only. Keep consumed attempts and independent full review. Record
worker release, handoff readiness and review dispatch separately.

### Process independent corrections while sources are under review

Use `Corrections` in the existing coordinator before the [verified queue](#dispatch-each-corrected-topic-when-ready).
Record every return immediately against its exact review digest and
attempt. Identify the affected pages, linked evidence, ordered sources,
audit dependencies and catalog entries. Launch any required source
correction through the same shared pool. Keep factual rechecks, both
answers and any required audit ahead of the dependent combined review.

1. At each return, readiness change and lease release, take the oldest
   eligible repair. Skip blocked work and continue with disjoint topics
   during source reviews, including a timeout or retry. Preserve all
   attempts. Do not wait for a group of corrections to accumulate.
2. Use the frozen catalog and exact relevant rows, headings, anchors and
   duplicate checks to establish independence. Hold a shared destination,
   missing contributor or uncertain dependency. Rebuild a changed catalog
   privately and recheck the whole catalog before installation. Withdraw
   stale preparation and dependent reviews on any changed input. Keep
   independent decisions only with identical reviewed inputs.
3. Submit each verified revision immediately. Rebuild its pins at dispatch
   and completion. Respect global holds, audit expansion, urgent retries,
   attempt limits, [bounded recovery](../ingest.md#bounded-timeout-recovery)
   and the single shared limit. No preparation holds a model lease.
   Record dependency waits separately from local work and slot waits.
   Keep the final whole-round verification and single-writer gate.

For the [offline S60 replay](../../tracking/ingest/stripe/replays/2026-12-29-s60/report.md),
reuse every original attempt and transport, including the failed review,
cleanup, fallback and identical retry. Verify both check formats, all
returns, answers, audits and installed hashes. Keep local measurements
separate from projected overlap and retained semantic judgments. No fresh
generation, campaign edits, installation, publication or start of S61.

### Prioritize ambiguous overviews during classification

For approved parallel Stripe refreshes, pin the [routing helper](../../scripts/stripe_routing_evidence.py)
with the order. Call `prepare` before the first submission, using the
trusted classification plan, exact current capture, original topic and
pre-round source catalog. Keep raw-only REST pages and deterministic
selector handling on their existing paths. Never use a proposed draft,
later verdict or installed page as prior coverage.

1. Check landing pages for qualified feature rows, preview labels,
   targeting options and exceptions. The helper flags link lists or
   tables with at least two distinct child paths and a qualified row.
   Include manually identified ambiguous cases. Read opening prose and
   consequential claims outside lists even on an unflagged page.
2. Run `prioritize` on eligible classification slots. Keep required
   ownership checks, audit samples, direct drafts, holds and urgent
   rechecks in place. Within the remaining slots put pages with more
   qualified rows first and retain tie order. This affects dispatch
   only. Preserve selection, classification authority and merge order.
3. Give both first-pass roles the same numbered rows and strongest
   complete prior sources. The helper selects up to three exact linked
   owners from the frozen topic. Resolve overflow, unlinked candidates
   and missing evidence separately. Read the best comparison in full.
   Require located support for each action, actor, limitation and
   exception before accepting redundancy. For example, preview access
   to rules cannot establish preview status for a migration. A reporting
   metric cannot establish which custom inputs can target offers.
4. Queue the independent coverage and answer audit immediately after
   approval of a proposed raw reference. Use the next eligible slot
   under the [shared audit policy](../ingest.md#share-idle-classification-slots).
   Preserve a reversed decision, both answers and reasons.
   Send any unique operational guidance through full source review.
   Leave an uncertain route open. Record first dispatch rank, time to
   verified classification, added bytes and final source release.

### Prepare linked evidence at routing time

1. Before drafting, compare consequential operations in the current
   capture with rules and references on the frozen topic. Follow the
   specific writer, operation, field and version. The helper currently
   recognizes Checkout Session updates that submit `line_items`. Check
   an add-on example against the documented treatment of retained and
   omitted IDs. Continue the ordinary topic and linked-evidence review
   for other operations and unmatched cases.
2. Verify each owner, heading, dated attachment in `raw_files` and Raw
   Sources, actual capture URL, date and hash. Keep variant queries
   distinct. Resolve a changed URL only through a matching dated chapter.
   A navigation link alone carries no factual authority. Hold unclear,
   missing, conflicting or multiple matches for explicit comparison.
3. Give the worker and independent reviewer the same pinned passages
   with dates and locations. Keep the full evidence available. Include
   the relevant comparison in the combined review and correction
   dependencies. Do not repeat large evidence blocks within one call.
   Use `recheck` before dispatch and acceptance. A changed route, topic,
   witness, approved source or rule invalidates affected preparation.
   Rebuild and repeat affected checks under the same shared pool.
4. Keep preparation outside model leases. Continue disjoint reviews.
   Record preparation time, first-use bytes, blocked intervals and any
   restart separately. The helper supplies questions and evidence only.
   Keep independent judgments, attempt limits, fallback and installation
   gates unchanged.

For the [offline S61 replay](../../tracking/ingest/stripe/replays/2026-12-29-s61/report.md),
select evidence before comparing with saved findings. Preserve every
attempt, correction, audit and answer. Separate earlier evidence from
retained judgments, measured local costs from modeled completion, and
coordinator waits from active work. No new generation or live round.

### Start verified direct assignments during classification

Only for a separately approved parallel Stripe refresh, pin the
[draft preflight helper](../../scripts/stripe_draft_preflight.py) with the
order. This exception covers existing factual assignments whose own routing
is complete. All provisional, raw-only, selector, disputed and review-first
routes retain their existing gates. A stricter campaign contract wins.

1. Before submission freeze the complete manifest and possible destinations,
   direct and review-first lists, rules, prior matches, linked owners, original
   index and audit sample. Complete the launcher, handoff and destination
   checks. Run the same concept and linked-evidence checks for an individual
   route as at the final freeze. No late verdict or candidate page establishes
   initial eligibility.
2. Use `direct_windows` on those inputs. Verify the exact URL, variant, both
   captures, diff and sole prior owner in the factual attachments and Raw
   Sources. Require the pinned concept, source and unique catalog rows. Hold
   all related jobs if an unresolved order could affect the same destination,
   topic or linked owner, including indirect dependencies. Hold missing or
   stale evidence. Save each decision and its version.
3. Continue classifying in priority order. Protect corrections, dependent
   reviews, comparisons, retries, required audits and expansion first. Use
   `available` only on a freshly rechecked window, with the verified predecessor
   receipts, reservations and current shared count. Use spare capacity as
   classification drains. Never displace a ready classification for an early
   draft. Keep the same atomic pool, hold, fallback and deadline controls.
   Reserve one physical source through review and any correction. Advance
   contributors in manifest order on the exact approved predecessor.
4. Recheck the same dependencies at acceptance and full routing freeze.
   Invalidate changed work and its dependents, stop on a hold or audit
   expansion, and repeat affected checks. Record first eligibility, actual
   dispatch, overlap, waiting and invalidations. Finish all routing, audits
   and the full index check before accepting the round for combined review.
   Keep the independent source checks and single-writer installation gate.

### Check the requested section and shared evidence before each attempt

1. Convert the verified route to a trusted `Placement` with its topic hash,
   exact level-two heading, action and any prior row. Resolve a section named
   in a classification with the reviewer before drafting. Use the ordinary
   dated section only when no specific destination was requested. Check
   `place` with the planned link and again with the rendered suggestion.
   Append requires an existing heading and no old row. Replacement requires
   exactly one matching row inside that section. Creation requires explicit
   authorization and an absent heading. Check the actual placement in the
   combined page and after installation. On rejection stop the unchanged
   route immediately, preserve the attempt and correct the coordinator order.
2. Collect required linked evidence from the order and unresolved returns,
   including any new combined findings. Use `companion` to check an approved
   same-round contributor, the exact dated chapter, raw attachment, URL,
   digest and numbered passages. Include governing prerequisites and
   exceptions. Maintain the requirement across later attempts until the
   originating review is resolved. Keep prior evidence checks in force.
3. Build one `shared_block` from the trusted order, placement and full set
   of companions. Prebuild both role inputs before issuing a worker. Send
   the block exactly once in each. Refer to it from the correction history
   instead of repeating passages. Keep the original reports intact. Rebuild
   from authoritative inputs and use `verify_pair` on both rendered inputs,
   then on the actual worker and reviewer prompts, at dispatch and acceptance.
   Include every dependency in the combined review and its invalidation set.
4. Stop a missing, duplicated, stale or asymmetric handoff before spending
   another call. Preserve the failure. A mechanical rerender can reuse the
   identical worker answer only if its own input and factual output remain
   valid. Require fresh full review of a changed submission, both answers
   and affected combined changes. No check resets limits or waives review.

For the [offline S62 replay](../../tracking/ingest/stripe/replays/2026-12-29-s62/report.md),
reuse the frozen inputs, all attempts, linked evidence, review results and
durations. Verify every return, answer, audit, reversal and installed hash.
Separate direct detections from retained judgments, measured local cost
from estimated elapsed time, and scheduling changes from avoided retries.
No fresh generation, wiki edits, publication or start of S63.

### Draft independent Account Sessions chapters

In a separately authorized parallel Stripe refresh, pin the
[chapter and retry checks](../../scripts/stripe_section_review.py). Keep
the serial default everywhere else. Stricter campaign limits take precedence.

1. Finish routing, coverage, concept and catalog checks for the entire round.
   Use `reserve` only for direct, same-URL embedded component guides already
   attached to the Account Sessions object and routed to the embedded
   components concept. Pin the full owner and topic, both dates, diffs, prior
   matches, routes and explicit prerequisite decisions for every contributor.
   No expansion, secondary owner, shared prose edit, changed scope, pending
   audit, disputed placement or ambiguous title qualifies. Continue early
   assignments serially through the full freeze.
2. Review links on both dates and substantive dependencies, including across
   owners. Preserve manifest order for related chapters. Require approved
   prerequisites with current hashes. Keep mutually dependent drafting or a
   need to read a predecessor's new text serial. Uncertainty means serial.
   Hold one exclusive physical reservation. Use `ready` under the same
   shared pool only for spare slots after other ready destinations, corrections,
   reviews and audits. Recheck the plan and every dependency before dispatch
   and acceptance. Preserve holds, fallback, deadlines and attempt limits.
3. One worker and separate full review per chapter. Render and validate a
   complete private candidate against the frozen page with only that chapter,
   its raw attachment and Raw Sources row added. Pin the exact chapter,
   contributor, plan, reviewed candidate, evidence, answers and review.
   Only the coordinator may `assemble` these contributions in manifest order.
   Verify every heading, link, attachment, older passage and concept change on
   the result. Require a fresh full combined review of the complete assembled
   owner, topic and dependencies before installation. Invalidate affected
   receipts and dependent reviews on drift, conflict or reopening. Return to
   serial processing if independence fails. Never transfer an approval to
   changed text or a different baseline.

### Check rejected orders before retry

1. Before first dispatch and every retry, check dated headings against all
   existing and reserved anchors with `collisions`. Resolve case, spacing and
   Unicode conflicts explicitly. Pin the distinct display title, owner,
   topic, operation, old anchor and coordinator decision. Keep the old target.
2. Read every returned change and rejected shared suggestion. Run
   `retry_holds` as a second check. Stop for any missing passage or placement
   decision, even if the text check misses it. Resolve against dated,
   hash-verified captures and exact numbered lines. Include each required
   passage once in the common block and use the existing paired prompt
   checks. Narrow scope only with an explicit supported disposition.
3. Run `placeholder_hits` on the rendered source and concept proposal.
   Send the actual substring, line and surrounding text with a precise
   correction instruction before the next attempt. A match inside a word
   can explain a false positive. Keep the original validator mandatory and
   preserve verbatim evidence. Never suppress a hit or rewrite a quote.
4. Record the reports, decisions and evidence fingerprints with `retry_check`
   before reissue. Recheck the actual rendered inputs and archived prompts.
   Retain all failed attempts, revalidate and require full independent review,
   both answer checks and affected combined reviews. No automatic acceptance,
   extra attempt or reset of the existing limits.

The [S63 replay](../../tracking/ingest/stripe/replays/2026-12-29-s63/report.md)
uses archived attempts and durations only. Preserve every return, answer and
audit. Separate measured checks, scheduling estimates and retained judgments.
No live ingestion or publication is part of the replay.

### Verify the page URL and each chapter URL

For future approved parallel Stripe refreshes pin the
[correction order helper](../../scripts/stripe_correction_order.py) with
the rules. Run both checks below before allocating model capacity. The
existing provider, early drafting, approval and shared pool limits apply.

1. Run `owners` on the complete frozen order, resolved routes and original
   source files. Keep raw references outside the factual order. An early
   direct job needs the same check on its fully settled owner and a repeat
   at routing freeze. Defer it if another assignment could change that
   owner. Preserve an existing page URL. On an approved legacy page with
   no URL, reserve the first factual contributor's exact URL in manifest
   order. Record that choice once, along with the baseline, titles, routes
   and every chapter's own URL, query, raw date and digest. Resolve duplicate,
   malformed or disputed identities before proceeding.
2. Use `check_order` on the rebuilt plan before dispatch. For a serial
   successor require the exact approved predecessor, its independently
   recorded receipt hash and the current baseline. For a separately
   authorized independent chapter use the frozen owner and its own
   reservation under the Account Sessions procedure. Verify all chapters
   again after serial assembly. Supply both identities to each role.
3. Run the same check on the rendered page before review and acceptance.
   Pass the **pinned page URL** to the page validator. Validate the chapter
   against its **own** capture header, digest, dated heading, citation,
   frontmatter attachment and Raw Sources entry. Never learn the expected
   URL from the draft. Keep the standard validators and quote checks.
4. Hold the affected owner and successors on an identity failure. Preserve
   the failed attempt, diagnose the order first and block automatic redrafting.
   Reuse unchanged worker output only after proving identical valid inputs,
   correcting a purely mechanical check and rerunning all validators.
   Require independent full review. Changed orders, evidence or wording
   require fresh work within the existing limits.

### Prepare dependencies before combined review

1. At routing freeze record every ordered contributor per physical file.
   During initial review collect explicit prerequisites, any required audit,
   the topic, catalog rows and relevant versioned cross-references. As
   approvals arrive, call `earlier_document` for dated prior evidence and
   `prepare_links` for approved companion passages. Check exact source,
   attachment, date, operation, API version, heading and numbered lines.
   In particular compare examples with release defaults and options, pricing
   overviews with the detailed operation and reader access with the token
   object. Keep preview and GA separate. Include additional dependencies
   found by full reading. A missing or ambiguous match requires a decision.
2. Before combined review, run `dependencies` to prepare the consequences
   of reopening any contributor. Include every serial successor, transitive
   dependent and linked approval. Bind the plan to verified receipts,
   baselines, evidence, routes, rules, topics, catalog and audits. Recompute
   changed branches and the complete dependency check before acting.
   Prepare privately without a model lease. Record the preparation time.
3. On receipt use the existing report and packet binding. Confirm the
   affected chapters or a topic-only change. Run `affected` with the exact
   reviewer digest and a freshly rebuilt plan. Preserve every request.
   If the scope is uncertain or cyclic, block affected dispatch until
   resolved. Invalidate dependent approvals in reverse order. Recheck in
   prerequisite order on each newly approved predecessor. Rebind refreshed
   evidence once per role with `shared_block` and `verify_pair`. Keep
   full independent source, answer, audit and combined checks. Use the
   [disjoint correction queue](#process-independent-corrections-while-sources-are-under-review)
   immediately for unrelated ready work. Retain the single-writer close.

The [offline S64 replay](../../tracking/ingest/stripe/replays/2026-12-29-s64/report.md)
freezes initial plans before comparing returned reports. Verify every
original attempt and correction, the two URL failures and foreign-URL
controls, the ordered Radar rechecks, both release versions, all answers
and installed hashes. Distinguish measured local work, modeled overlap and
retained judgments. No model dispatch, wiki or queue changes, publication or S65.

### NetSuite conflicts and role recovery

For future explicitly approved parallel Stripe rounds, retain the checks
above and pin both the [comparison helper](../../scripts/stripe_ingest_checks.py)
and [scheduler](../../scripts/stripe_ingest_scheduler.py).

1. Use `ReviewIndex` on independent factual approvals across concepts.
   Compare Price metadata precedence against dynamic matching for the same
   NetSuite item field. Keep recurring and one-time scope, including contrary
   guidance on whether one-time metadata is supported. Compare the deposit
   line for a won dispute reversal across payout and dispute guides. Do not
   treat a fee refund as the reversal. Attach exact passages, approved
   takeaways and proposed warnings to the existing merge review. Recompute
   on every approval, replacement or withdrawal. Keep the ordinary
   cross-guide comparisons and source audits even when no pattern matches.
2. Follow [bounded recovery](../ingest.md#bounded-timeout-recovery). Hold the
   shared `CallPool` lease around `run_role(..., pool=pool)`. Use the approved
   deadline and a separate two-second cleanup bound. Record the
   `RoleTimeout.recovery` evidence and the order and prompt hashes. If
   eligible, release the old lease and reacquire under the reduced cap for
   the single pinned transport retry. Treat `CleanupError`, a hold, quota or
   exhausted transport budget as a stop. Never retry a partial response as
   a semantic correction. Restore capacity only at an idle, verified boundary.

For the [offline S48 replay](../../tracking/ingest/stripe/classification-pilot/runs/2026-12-26-s48-recovery/report.md),
use saved S48 orders, attempts, approvals, audits and call timings. Freeze
detections before grading against the first merge and corrections. Check
both NetSuite conflicts, one-time price scope, eight affected pages,
negative controls and the historical S47 and S46 cases. Verify the first
and final page hashes. Test recovery on local disposable processes only.
Separate measured cleanup, modeled critical-path savings, coordinator work
and hypothetical overlap. No model dispatch, campaign or wiki edits,
publication or S49 activation.

### Webhook classification

In approved Stripe classifications, check both answers independently
against the dated capture. When a page covers several webhook formats,
keep each API instruction with its actor, account scope, handler format,
version and applicable SDK exceptions. A version name alone cannot select
the event format.

For example, the November 7 [receiving guide](../../raw/stripe-webhooks-2026-11-07.md)
uses `event.context` to select an account-specific API key in the snapshot
example. Its Clover+ **thin** organization handler requires manual
`Stripe-Context` on API calls except `.fetchRelatedObject()` and
`.fetchEvent()`, which supply it automatically. Check a new capture on
its own terms. Never infer a universal rule from the example.

1. Run [`check_claims`](../../scripts/stripe_ingest_checks.py) on the
   pinned raw and each classification submission before the existing
   independent review. Bind the finding to the attempt, raw, answer and
   checker hashes. Attach the exact claim, governing heading, instruction
   and available contrasting example lines to that review. Rerun after
   correction or changed inputs. Keep the receipt unchanged.
2. Require a specific disposition of a `webhook_context` finding in the
   review reason or required changes. Hold an unanswered finding. Correct
   an overbroad claim within the original attempt limit and require full
   independent review. The English check is a prompt for review. Keep
   the full read even when it raises nothing. Keep all three fixed audits
   and expand on any material partial or failure.

For the [offline S49 replay](../../tracking/ingest/stripe/classification-pilot/runs/2026-12-26-s49-context/report.md),
freeze checks on the 65 original submissions before comparing with the
correction or audit. Test all saved handoffs, earlier safeguards and final
page hashes. Distinguish observed elapsed time and measured local work
from estimates conditional on early correction and a clean fixed sample.
Keep the historical results unchanged. No new model calls, collection,
wiki edits or publication.

## Known `url_fixups`

- None confirmed yet. Add `[pattern, replacement]` pairs to the `[stripe]` table in `psp_config.toml` as malformed links are found during runs.

## Known GitHub integration repos (manual path — see `github-repos.md`)

Not in `llms.txt`; ingest via the GitHub repo workflow:
- `stripe/stripe-node` (`raw/github-stripe-node.md`)
- `stripe/stripe-ios` (`raw/github-stripe-ios.md`)
- `stripe/stripe-android` (`raw/github-stripe-android.md`)
- `stripe/stripe-react-native` (`raw/github-stripe-react-native.md`)
- `stripe/react-stripe-js` (`raw/github-react-stripe-js.md`)
- Stripe Postman collection (`raw/github-stripe-postman.md`)

## Wiki placement

- Per-PSP index: `wiki/stripe-index.md`
- Company page: `wiki/companies/stripe.md`
- Platform concepts: `stripe-*` (e.g., `stripe-radar`, `stripe-payment-intents`)
