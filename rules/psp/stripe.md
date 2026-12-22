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

### Stripe coordinator and merge checks

Follow [staged merge preparation and review](../ingest.md#staged-merge-preparation-and-review)
within the approved round. The S41 replay is read-only and reuses the historical
decisions. The standing campaign still requires serial drafting unless the user
separately approves a round-specific exception.

For approved parallel Stripe rounds apply [the shared scheduling rules](../ingest.md#scheduling-an-approved-parallel-round)
with [the Stripe scheduler](../../scripts/stripe_ingest_scheduler.py).
S43 alone has approval for ten shared calls and ten distinct concurrent
source destinations, with fallback to eight. Keep classification and its
audit ahead of drafting. Keep one writer and stop after local validation.
Use one admission directory across all roles. Check service errors every
two seconds. For S43 allow 100 seconds per first call, or 180 seconds for
prompts of at least 128 KiB. A transient failure permits one retry on the
same order with the previous 390-second ceiling. On a quota signal pause
immediately. Restore ten after recovery only at an idle audited boundary.
These are operational settings for S43. Preserve the standing limits on
other rounds and the unchanged historical pilot inputs.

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
