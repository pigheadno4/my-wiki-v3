# Rule: Ingest a raw file → wiki pages

> This rule governs turning **one** raw file into wiki pages. You arrived here from the CLAUDE.md Workflow Index. Collection (manual or PSP-bulk) happens first; this rule is the shared back end both pipelines converge on.

## 🛑 ONE SOURCE AT A TIME — NEVER BATCH

> Ingest exactly **one source unit per cycle**. For normal sources, the source unit is exactly one raw file. Before writing any wiki page you MUST `Read` the **full** source unit end-to-end — never from a partial read, a summary, or several source units in parallel. Complete one source unit's entire cycle (concept audit → source → company → concept → comparison → contradiction check → index → log) and mark its todos done **before** starting the next source unit.

This is the single most important rule. Batching produces shallow summaries, missed details, and malformed pages. It was confirmed in smoke testing: **no batch, process one by one, read the full raw content, then ingest.**

## Selective-ingest routing boundary

Complete canonical raw collection does not require routine source generation
for every page. Use these three dispositions:

```text
source_required  = full source generation plus independent review
raw_reference    = navigation-only raw; no routine source generation
semantic_triage  = one complete strong-model read to decide the disposition
```

`## Raw Sources` records raw pages read completely and used as factual evidence
for a source body. `## Related raw API references` records navigation-only raw
pages that were not used as factual evidence. A related raw page may establish
that a documentation target exists, but it cannot support claims about that
page's behavior until it is read completely through the applicable query,
triage, or ingest workflow.

Metadata classification from titles, URLs, documentation hierarchy, or an
inventory never authorizes facts from an unread page.

**Check the provider's approved scope before semantic triage.** For an explicitly
designated raw-only API reference set, verify each identity and hash, register
the immutable snapshot and its searchable navigation metadata, then finish as
`raw_reference`. Skip semantic workers, source drafting, concept edits and
factual citations. Keep a broken or ambiguous identity open for reconciliation.
On a new version, keep the complete diff and queue consequential changes for
review of affected claims. A review flag alone never schedules a source draft.
This route also applies to object and operation pages containing unique fields
or behavior. Only a separate approved promotion changes it.

For other endpoints, before assigning
`raw_reference`, route an endpoint to `semantic_triage` whenever metadata
cannot rule out that it is the sole authority for required request fields;
durable failure or propagation behavior; deletion or lifecycle semantics;
uniqueness or idempotency constraints; or state-transition semantics. CRUD
shape or schema-heavy content alone cannot justify `raw_reference`. A complete
triage read may still resolve to `raw_reference` when it finds no unique
durable facts that warrant a curated source.

A query may recommend promotion, but only user approval changes the disposition
to `source_required`. Once approved, a missing source is queued for generation
even when the raw hash has not changed.

The [Stripe classification replay](psp/stripe.md#historical-classification-pilot)
designates ten raw-only REST references on isolated historical copies.
Keep the approved live Stripe campaign workflow in force.

## Coordinator-controlled parallel-review campaign exception

Coordinator setup remains below. Delegated website workers/reviewers use the
consolidated `rules/ingest-roles.md` reading exception in CLAUDE.md. The coordinator
supplies concise provider-specific scope notes; roles do not reread this general
file or provider/history documents. The role entry also defines the two narrow
mechanical list repairs performed before review, with original handoff and diff
retained inside the attempt. Quotes and raw evidence are never normalized.

The default above remains mandatory for ordinary ingest. A campaign may defer
and reduce shared-file writes only when an exact, explicitly approved campaign
manifest **and an explicit provider-specific authorization** provide all of
these controls. A provider without its own authorization remains serial-only.

- Each worker handles exactly one source unit, reads it completely, extracts
  three to five verbatim quotes, and returns one isolated source candidate plus
  structured shared-file suggestions.
- Every first attempt receives a complete-source review by a different
  strong-model reviewer unless an exact, provider-specific live risk-gated
  pilot authorization defines its mandatory jobs, provisional jobs, fixed
  sample, fail-closed expansion, and pre-promotion audit. That reviewer checks
  the candidate, quotes,
  contradictions, unknowns, raw link, relevant concepts and source context,
  and the semantic validity of shared-file suggestions; reviewers do not
  reread the full company page, provider index, or provider log. A bounded
  correction may use targeted diff review only when its raw hash is unchanged;
  factual or uncertain corrections require another complete-source review.
- Workers and reviewers are repository-read-only. The coordinator remains the
  only writer of canonical sources, concepts, company pages, indexes, logs,
  counts, campaign state, and commits.
- The coordinator fully rereads the source only for a disputed or uncertain
  review, a retry with unresolved content risk, a high-risk page named in the
  manifest, or a page selected for final quality sampling.
- Source units remain independent. No candidate may combine several raw pages,
  and review approval is recorded per source before canonical promotion.

### Check the destination before drafting

Where an approved round explicitly allows [Stripe Apps selector extraction](psp/stripe.md#live-stripe-apps-selectors),
the coordinator may construct a provisional navigation receipt in place of
the classification worker. Keep the independent full read, both answers,
grounding, destination checks, fixed audits and single-writer close. A
structural match alone cannot settle a capture. This exception never applies
to factual drafting or its review.

During classification, give each worker and independent reviewer the closest
matching source candidates, including related overviews whose titles differ
from the URL. Check the source's subject and scope. A directory can point to
a proposed owner in this round only if that owner later receives factual
approval. Preserve the exact child URL and variant. Record the proposed
owners and evidence hashes. Surface a missing, ambiguous or rejected parent
to the coordinator while unrelated classifications continue. Resolve the gap
and review the corrected route before closing classification. A suggestion
does not establish coverage or override review.

For each proposed source, compare its purpose, actor and scope with the
concept definition, including its section heading. A product mentioned in
an example can be related navigation without being the primary topic.
Record a missing topic explicitly. Apply the concept decision table below
and review any proposed definition and reciprocal link before promotion.
For a proposed new source, check older factual attachments across URLs.
Compare matching guides and the current destination before choosing a dated
addition or a separate source. Preserve the evidence and canonical identity
of distinct implementations, query variants and versions.

If a reviewer rejects a coordinator-controlled concept, tag, target, anchor
or reciprocal link, return the order to the coordinator immediately. Stop
retries with the same rejected destination. Keep the approved evidence,
prior attempt, findings and any factual corrections. Resolve the topic or
identity, check for collisions, release the obsolete reservation and pin
the revised target and baseline before resubmitting. Rebuild all derived
tags, links, suggestions and catalog entries. Require independent approval
of the revised contribution and shared updates. Recheck dependent merges.
Leave ambiguity open. Ordinary content corrections retain the existing
attempt limits. Changing a route never waives a review or resets the budget.

### First-pass completeness

For Adyen website refreshes, use the [Adyen first-pass checks](psp/adyen-ingest.md)
in the original worker and review orders. [Check the rendered evidence](psp/adyen-ingest.md#verify-the-rendered-evidence)
against an independently frozen order on every dispatch, including a retry,
audit or authorized replacement. Block incorrect attachments. [Compare related
claims](psp/adyen-ingest.md#compare-related-claims-early) in each draft, answer
and shared change. Keep these prompts advisory. Before dispatch, verify the local
role launch settings and resolve each existing reciprocal row under its
actual heading on the frozen concept. Block a mismatched order before it
enters the pool. Check retained claims before drafting either answer. Verify
the actors, action, conditions and date again in each standalone answer.
For reader-directed instructions, [check who is named](psp/adyen-ingest.md#check-who-is-named)
in the exact passage before assigning an action, ownership or loss. Repeat
in each source field, dated comparison and shared claim. Include risk tables,
ordinary prose and captions. For thresholds and lifecycle branches, [compare
the controlling instructions](psp/adyen-ingest.md#decision-changing-exceptions)
before accepting a general rule. Retain unresolved conflicts on both routes.
Check each caption against its own guide and show the proposed row in
every pinned destination before accepting the source. Include those rows in
the first audit packet. Repeat on the actual shared page. Render the exact Markdown for independent
review. Compare related instructions and retained definitions across
contributors before combined review. These checks do not authorize a campaign.

For campaigns adopting this check, use the same full read and the same
independent review. Before returning a classification answer, source draft
or shared factual suggestion, check the retained action against its passage.
Who acts, on whose behalf, under which prerequisites, and in which version
or environment? Keep mandatory, conditional and optional steps distinct.
For a completion claim, verify the trigger and every required state, including
states conditional on a prior request. Check the governing heading and any
table notes. Do not broaden a limited preview or infer behavior from a link.

Include any local findings in that attempt's existing review order. Keep the
original submission, locations and decision. The reviewer checks the whole
capture independently, including unflagged claims. Resolve each finding with
evidence or return the claim for correction within the existing budget.
No automatic semantic edits, additional review pass or expansion waiver.

When a guide covers multiple event formats or SDK versions, check each
classification answer against the heading that governs the instruction.
Keep the account scope, format, version and any automatic exceptions with
the action. A qualifier on a different instruction cannot supply them.
Distinguish an example's credential choice from a general requirement.
Apply the [Stripe webhook check](psp/stripe.md#webhook-classification)
where that rule applies.

### Parallel source drafting and review

Use this option only within the approved website campaign exception above.
The provider sets the maximum number of active source jobs and the overall
worker budget. Without a specified source limit, keep one source job active.

1. Finish routing and freeze the source destinations, input hashes, concept
   context and audit sample. Approved parallel Stripe refreshes may use
   [verified direct assignments](psp/stripe.md#start-verified-direct-assignments-during-classification)
   during unrelated classification. The individual route must already be
   final and independently checked. Only the [second Stripe concurrency pilot](psp/stripe.md#second-stripe-concurrency-pilot)
   may overlap provisional drafting with unfinished routing under the safeguards below.
   Keep raw-only entries out of the queue. Validate
   shared link headings against the pinned concept before review. Supply the
   inventory evidence for directory decisions. Label superseded material on
   refreshes so the reviewer can distinguish dated guidance from current claims.
2. Assign one read-only worker per job. Reserve its resolved source path through
   drafting, independent review and any corrections. Allow another destination
   to start as soon as a slot is free. Keep jobs for the same destination in
   manifest order. Stop dependent work on an unresolved predecessor or drift.
   After **full** routing freeze, the narrow Stripe
   [independent chapter procedure](psp/stripe.md#draft-independent-account-sessions-chapters)
   may overlap read-only work inside one coordinator reservation. Keep physical
   assembly in manifest order and require full combined review.
   For approved Stripe refreshes [pin the page and chapter URLs separately](psp/stripe.md#verify-the-page-url-and-each-chapter-url).
   Stop an identity mismatch for coordinator review before another model call.
3. Immediately after rendering, run the wiki formatting checks on the source
   and the proposed concept edit in memory, using the pinned baseline and
   planned link targets. Record the attempt, input hashes and line-specific
   findings before sending it for independent review. Return a rejected
   draft for correction within its existing budget. Keep quoted evidence
   unchanged, even if the published wording needs a faithful paraphrase.
   Never silently replace a placeholder or strip a warning. Repeat validation
   on the assembled and installed pages.
   A fresh independent reviewer may begin as soon as that candidate is ready
   while other workers continue drafting. Keep full reads, quote checks,
   review scope and retry limits unchanged. Record each attempt, its evidence,
   target, start, end and outcome. A pause stops new assignments.
4. Only the coordinator combines approved contributions. Keep shared files
   isolated until all reviews pass. In a campaign using the staged merge
   procedure below the coordinator may prepare a private copy of a destination
   as soon as all its contributors have approved receipts. A pending reroute,
   failed audit or changed dependency invalidates the affected work. Preserve
   unresolved cases in the open ledger.
   For Stripe [prepare the correction order and passages](psp/stripe.md#prepare-dependencies-before-combined-review)
   with the initial approvals. Recheck only the affected dependencies on
   return and keep the complete final verification.

### Scheduling an approved parallel round

Use the round's approved limits. These controls grant no additional slots.

- Count active calls across **all** workers, reviewers, auditors, retries and
  helper processes. Atomically check the total and reserve a slot before
  dispatch. On fallback let outstanding calls finish. Admit nothing while
  the total is at or above the reduced limit, including calls on retired
  slots. Release only after the child exits. Resume the higher limit only at
  an idle stage boundary after successful recovery and verification.
- Measure elapsed time from dispatch with a monotonic clock. Record the
  oldest call, explicit service capacity signals and a bounded role deadline.
  On capacity trouble or timeout, stop and reap that call before retrying.
  Reduce admission first. Retain the failed attempt and retry only the
  identical pinned order. Never accept partial output or race duplicate
  attempts. Pause dispatch on exhausted transport retries or a quota hold.
  Keep semantic correction budgets, independent review and audits intact.
- When an approved predecessor releases a shared destination, prioritize its
  next eligible contributor over unopened destinations. Keep manifest order
  within each path. A failure or route change blocks dependent drafts until
  the coordinator resolves the issue. Other destinations can continue.
- For Adyen refreshes, apply the [contributor priority rule](psp/adyen-ingest.md#prioritize-outstanding-contributors)
  only when choosing between eligible unopened sources. It cannot release a
  shared page, bypass review, delay a required correction or change admission.
  [Record each completed source review](psp/adyen-ingest.md#record-each-completed-source-review)
  at release through the same coordinator path, including an authorized
  replacement. Do not wait for unrelated topics or a separate polling turn.
  [Prepare each approved contribution](psp/adyen-ingest.md#prepare-each-approved-contribution)
  privately while siblings finish. Recheck every dependency before assembly
  and dispatch. Invalidate affected contributions and dependent reviews on
  a reopening. Only the coordinator can assemble and install the final page.
- Record dispatch, completion, reservation, release, wait, fallback and
  recovery times. Report time above the reduced limit while draining and
  any admissions that exceeded it separately. If a control never triggered,
  distinguish test coverage from live observations.

### Bounded timeout recovery

For approved rounds using this safeguard, isolate each local role in its own
process group. Apply one monotonic deadline across input, output and exit.
An open pipe, a helper that outlives its launcher or continuous output must
not restart the clock. On timeout or capacity failure, reduce admission,
discard partial output and stop only the affected group. Hold the lease
through bounded cleanup. Verify direct-child reap and group disappearance
before admitting an identical retry. If either is uncertain, persist a hold
for every dispatcher and stop retries until the coordinator verifies recovery.
Record deadline, stop, cleanup, release and retry separately. Do not credit
time saved on one call while another call still blocks the same stage.

### Share idle classification slots

In a parallel round that adopts this policy, queue comparisons with earlier
guides and missing coverage checks as soon as the route has independent
approval. Bind the check to that receipt, the raw hash, proposed owner and
earlier evidence. Discard stale conclusions after a reroute. Keep the
provider's ordinary review allocation while classification has queued work.
As the queue drains, lend unused slots to ready comparisons in approval
order. Protect unfinished classification, corrections and the fixed audit
sample first. Use the same atomic admission pool, reduced limit, pause and
retry controls for every call. Log readiness, dispatch and completion.

Complete every required comparison, coverage check and classification audit
before freezing the full round. Block drafting on an unresolved dependency,
expanded audit or drift. Lending slots alone does not permit early drafting.
Only the separate Stripe exception above permits a verified direct assignment
to start while unrelated classifications remain open.

**Pipeline safeguards for the isolated replay.** Freeze the audit selection
algorithm and all potential destinations before dispatch. A source can start
after its own approved triage if no unresolved earlier route could select its
target. Reserve the path in manifest order through independent review and
corrections. Use the same total slot budget across stages. Record the overlap
and any provisional work that is invalidated. Finish the complete triage
audit, including expansion, before accepting any provisional contribution.
Exclude failed routes and their dependents, then apply the normal source audit
and single-writer close. An early draft never authorizes an early wiki edit.

Unless the provider-specific authorization permits incremental promotion,
after all reviews finish the coordinator groups reviewer-approved shared
updates by target and applies each target once instead of repeatedly editing
the same file. An incremental authorization may let the coordinator promote
one approved job while unrelated workers and reviewers continue, but it must
keep canonical writes serial, apply only that job's reviewer-approved updates,
and defer company, provider-index, provider-log, and count updates until the
campaign close:

1. Merge approved durable facts and planned source wikilinks by concept and
   apply each concept update once, before the corresponding sources.
2. Write the individually approved source pages.
3. Verify contradictions and fact-based reciprocal concept citations; repair a
   defect if one is found.
4. Update the company page, provider index, provider log, and calculated counts
   once for the campaign.

Incremental promotion never weakens the approval gate: a candidate remains
non-canonical until its own independent review is approved. A pause stops new
promotion work but preserves already promoted approved jobs and their attempt
evidence. Campaign-close validation still covers the complete promoted set.

Concept updates still precede the corresponding canonical source promotion.
Company and provider indexes are exhaustive reverse catalogs; a concept cites a
source when that source contributes a durable fact. A navigation-only source
link does not force a reciprocal concept citation.

### Staged merge preparation and review

These controls govern coordinator work inside an approved campaign. They grant
no additional concurrency, provider scope, publication or live write authority.
Keep full reads, independent first reviews, fixed samples, expansion on a
material audit finding and the single writer. A stricter round contract wins.

1. Freeze an ordered list of contributors per destination after routing.
   Index factual owners from `raw_files`, separately from navigation links.
   Cache identity checks by exact URL, evidence hash, baseline hash and rule
   version. Invalidate missing or changed inputs. Automatically prepare orders
   for unambiguous approved routes. Send a collision, new concept, uncertain
   scope or disputed match to the coordinator. Record each transition.
2. Keep the approved text, proposed facts, warnings, reciprocal citations
   and navigation metadata separate. A destination is ready only after every
   expected contributor has an approved receipt on its pinned baseline.
   Assemble in manifest order. Precompute links, ownership, counts and
   differences while other destinations finish. Hold final merge decisions
   until the source audit passes. Build the catalogs and logs once.
3. Before requesting review, independently reconstruct each mechanical edit
   from approved inputs. Verify exact routes, headings, captions, qualifiers,
   variant availability, complete evidence ownership and retention of prior
   content. For an exact insertion of approved navigation, a reciprocal link
   with no new claim, or a generated catalog, count or log entry, an independent
   deterministic comparison may satisfy the merge check. Require the whole
   change to match. A missing field, stale pin, unexpected edit or ambiguous
   scope blocks automatic acceptance. Preserve every reported defect.
4. Require independent semantic merge review for combined factual additions,
   new or revised concept prose, material qualifications, contradictions,
   lifecycle or eligibility changes and any uncertain effect. Provide the
   approved changes together, the affected context, prior warnings and all
   relevant dependencies. Expand to full context when needed. Keep each
   original full-source approval. A new factual change goes back through
   source review. A mixed page must satisfy both kinds of checks.
5. Record separately the hashes of factual content, navigation, shared updates,
   assessed dependencies and the complete output. Reuse a decision only for
   its exact approved scope with unchanged evidence, baseline, rule version
   and inputs. Recheck every dependent of a changed fact, route, qualifier
   or anchor. A purely mechanical navigation repair leaves independent factual
   checks reusable only when their inputs and meaning are unchanged. An old
   whole-page approval applies only to the identical page. Regenerate the
   plan and verify every final page hash before the single-writer close.

Report elapsed time for preparation, review, rework, waiting and validation
separately. Keep cached replay timings distinct from estimates for fresh
reviews. Compare the final pages, unresolved cases and known failure cases
against the frozen control.

### Prepare conflicting claims during drafting

Where enabled, the coordinator can index each **independently approved
factual contribution** privately while other drafts continue. Compare
claims about the same subject across sources. Put the relevant passages
side by side with their dates, actors, scope, version, raw locations, source
destinations and receipt hashes. Keep examples distinct from rules and
absence of confirmation distinct from a prohibition. Never use navigation
as factual evidence. Refresh affected comparisons whenever an input changes.

Prepare possible wording and reciprocal links early. Keep the approved
drafts intact. A candidate is a question for independent review. No match
does not clear a page. Wait for all contributors and the source audit before
making merge decisions. Give the reviewer the combined context, candidates
and any proposed changes. Require explicit dispositions and recheck affected
dependencies. Preserve both sides of an unresolved discrepancy with dated
warnings. New factual changes still require full source review.

Measure preparation separately from waiting, review, repair and validation.
Count concurrent work only once. A saved replay may test early detection
and reconstruct approved changes. It cannot establish how quickly a reviewer
would resolve a new issue.

### Check earlier summaries when a claim changes

For a refresh, compare each consequential new or narrowed claim with earlier
summaries, including older URLs, company prose, concept text, warnings,
tables and captions. Search by the operation and its aliases as well as
backlinks. Include every dependent page even when its raw hash is unchanged.
Do this during the concept audit and before accepting the merged pages.

1. Pair the old and new passages with their dates, raw hashes and locators.
   Compare sender with recipient, permission with requirement, eligibility
   with runtime evidence, canceled with expired, and count with denominator
   and period. Check the network, channel, currency, market and SDK version.
   A regional option cannot establish exclusivity. A table length cannot
   establish global coverage. A later omission alone cannot establish removal.
2. Record whether each prior statement still applies, needs a dated
   qualification, conflicts or is outside scope. Preserve historical facts.
   Correct every authorized affected page. Escalate an out-of-scope edit to
   the coordinator with the exact reader and evidence. Keep unresolved
   differences visible on both sides. Automation may flag claims for review
   but cannot resolve them.
3. Use the existing first review and dependency checks. Invalidate affected
   approvals on a change, verify both the old entry point and the specific
   guide, and test a question starting at each. Keep raw-only references
   searchable without creating a summary. Align shared captions and reconcile
   distinct source summaries separately from changelog and navigation links.
   Record searches, dispositions and remaining gaps in the round evidence.

### Prepare provisional warnings

Where enabled, compare like operations across approved contributions. Match
the object, actor, route, speed, market, environment and version. Distinguish
typical arrival from a deadline, business days from elapsed hours and one
request object's fields from another's. Preserve differing scopes. Record
overlapping estimates separately from incompatible instructions.

As soon as both sides have independent approval, prepare a private warning
proposal with exact passages, dated links, affected sources and topics, and
the question the reviewer must settle. Bind it to all contributors, rules,
baselines and review receipts. Replace it when a side changes and withdraw
it on invalidation. Continue to check the entire combined change, including
cases outside the automatic patterns. No proposal edits an approved draft,
settles a conflict or waives any review. Apply the staged merge gates above.

When comparing configuration rules, retain the object, field, competing
settings, direction of precedence and applicable workflows. Distinguish
whether a setting is supported from which setting wins. For accounting
claims, compare the same event and record component. A charge reversal, a
fee and its refund may be separate postings. Require support in the approved
claim and its cited raw passage. Keep all affected sources and concepts
linked to the question, including later approvals on a different topic.
Unresolved cases need dated warnings and independent review of each changed
page. Retain the original approvals and all unaffected review decisions.

Validation is layered rather than repeated globally after every page:

- Worker handoff: raw hash, canonical URL, result schema, and verbatim quotes.
- Reviewer handoff: complete-source review and candidate/suggestion approval.
- Campaign close: validate every promoted source and touched concept, then run
  provider count, link, duplicate-entry, raw-hash, and capsule checks once.
- The coordinator alone exhaustively checks the company page, provider index,
  provider log, links, and counts once at campaign close; it does not perform
  a default third full-source read.
- Run the full unit suite when code, rules, or validators changed. A
  documentation-only mature campaign uses the targeted and capsule checks.

The immutable approved manifest records three distinct audit job IDs before
execution: one standard page, the longest or schema-heaviest page, and one
ordinary manifest sample. Any material partial or fail expands the audit to
every campaign page.
Broken links, duplicate index/company entries, hashes, and counts are always
checked across the complete campaign.

For GitHub, the source unit is exactly one approved SHA work item, which may
contain multiple package releases sharing that SHA. Read the complete current
source and changelog pages, every assigned release record and comparison, the
snapshot manifest, and every assigned raw file in full before writing wiki
content. Do not claim to have read the whole upstream repository.

## MANDATORY setup

> Use `TodoWrite` to create **one todo item per step below** before starting any work. Mark each item completed as you finish it — never batch completions. The **concept audit (step 2) must be completed and marked done before any other page is created.**

1. **Read the full raw file.** Open the entire raw file. For GitHub, read the approved work item and every assigned source page, changelog, release record, comparison, snapshot manifest, and raw file per `github-repos.md`. Do not summarize from a partial read.
   - **Grounding gate:** before writing anything, extract **3–5 verbatim quotes** (with their location in the raw file) that the summary will rest on. This forces grounding and cuts hallucination — especially important on cheaper models.

## Phase 2 — Wiki ingest (after Phase 1 raw file is approved)

2. **Concept audit (FIRST, MANDATORY).** Scan `wiki/concepts/` for any existing page covering the same topic as the source.
   - On refresh, [check earlier summaries](#check-earlier-summaries-when-a-claim-changes) for claims affected by this source.
   - If a related concept page exists: update it now with new facts from the source. Do not defer.
   - If no concept page exists for a major new product or topic area: create one now, before moving to step 3.
   - Use the decision table below to decide whether a new concept page is warranted.
3. **Source summary page** in `wiki/sources/` (filename `source-<slug>.md`, **not** dated):
   - New source page → include `raw_files:` in frontmatter with the dated raw filename.
   - Adding to an existing source page (e.g., a re-collected/changed version, or a 2nd raw file on the same topic) → prepend the new dated raw filename to the existing `raw_files:` list (**newest first**), and add the new content/delta to the body.
   - GitHub source page → keep one cumulative `wiki/sources/<company>/github/source-github-<repo>.md` page plus `changelog-github-<repo>.md`. List each nested snapshot manifest as its root-relative path under `raw/` in `raw_files:` (for example, `github/paypal/paypal-js/snapshots/2026-07-20-a1b2c3d/manifest.json`, newest first). Link package release records, comparisons, and exact raw files with path-qualified repository-root paths; do not use an unqualified `[[manifest]]` link.
4. **Company pages** in `wiki/companies/` — create or update. Update `source_count`.
5. **Concept pages** in `wiki/concepts/` — create or update per the decision table.
6. **Comparison pages** in `wiki/comparisons/` — only if the source **substantively compares** two or more companies (pricing differences, feature comparisons, migration guides). A passing mention of multiple companies does not warrant one.
7. **Contradiction check** — compare against existing wiki content; flag with a `> [!warning] Contradiction` callout on both pages.
8. **Update the index** — add/update entries in the **per-PSP index** `wiki/<psp>-index.md` for PSP-specific pages, and in the **root** `wiki/index.md` for cross-cutting pages (comparisons, analyses, generic concepts). See `lint.md` for the split rule.
9. **Append an entry to `wiki/log.md`.**
10. **Self-check** — run `python scripts/validate_wiki.py <the pages you touched>` and fix anything it flags (missing frontmatter fields, `raw_files:` that don't exist, unresolved wikilinks, leftover placeholders).

### Concept page decision table

| Situation | Action |
| --- | --- |
| New topic area — first source on this subject | Always create a concept page |
| New PayPal/Stripe/Adyen (or other PSP) product not yet in `wiki/concepts/` | Create a concept page |
| Supplementary page — 2nd+ source on an already-covered topic | Update the existing concept page instead |
| Thin content — setup guides, test values, troubleshooting, error code tables | Skip concept page; update existing one only if new concrete facts emerge |

**Naming reminder**: prefix platform-specific concepts with the company slug (e.g., `paypal-vault.md`). Generic industry concepts need no prefix (e.g., `disputes.md`, `agentic-commerce.md`). Ask: "does this concept exist independently of one platform?" If yes, no prefix. If 3+ source pages exist on a topic with no concept page, that is a gap — create the concept page. **Generic concept pages link to platform-specific implementations, they do not duplicate them** — e.g., `disputes.md` explains the concept and links to `[[source-paypal-disputes-api]]`; it does not re-list all 9 PayPal endpoints.

## Copy-paste templates

> Fill the blanks — do not paraphrase the structure. (Templates make output reliable across models.)

**Source page frontmatter:**

```yaml
---
title: "<source title>"
type: source
date_ingested: <YYYY-MM-DD>
original_format: <article | paper | report | transcript | notes | webpage | github-repo | image>
raw_files:
  - "<slug>-<YYYY-MM-DD>.md"
tags: [<tag>, <tag>]
---
```

**Source page body skeleton:**

```markdown
## Overview
<2–4 sentences: what this source is and why it matters>

## Key takeaways
- <takeaway grounded in a quote you extracted>
- <takeaway>

## Details
<structured detail: products, parameters, limits, flows — grounded in the raw file>

## Related
- Companies: [[<company>]]
- Concepts: [[<concept>]]

## Raw Sources
- [[<slug>-<YYYY-MM-DD>]] — <one-line description>
```

## Worked example (raw excerpt → finished page)

**Raw excerpt** (`raw/stripe-payment-intents-2026-06-02.md`):
> "A PaymentIntent transitions through statuses: `requires_payment_method`, `requires_confirmation`, `requires_action`, `processing`, `succeeded`. Use the `client_secret` to complete the payment on the client."

**Finished `wiki/sources/source-stripe-payment-intents.md`:**

```markdown
---
title: "Stripe PaymentIntents API"
type: source
date_ingested: 2026-06-02
original_format: webpage
raw_files:
  - "stripe-payment-intents-2026-06-02.md"
tags: [stripe, payment-intents, checkout]
---

## Overview
The PaymentIntents API tracks a payment's lifecycle on Stripe from creation to completion.

## Key takeaways
- A PaymentIntent moves through statuses: `requires_payment_method` → `requires_confirmation` → `requires_action` → `processing` → `succeeded`.
- The `client_secret` completes the payment client-side.

## Related
- Companies: [[stripe]]
- Concepts: [[stripe-payment-intents]]

## Raw Sources
- [[stripe-payment-intents-2026-06-02]] — verbatim docs page
```

## Task → model routing (cost-efficient, quality-preserving)

When using cheaper models (DeepSeek/GLM) for volume, route by judgment level:

| Task | Judgment level | Model tier |
| --- | --- | --- |
| Bulk source-page summaries (templated) | low — fill a template from one raw file | **cheap model OK** |
| Frontmatter / index/log line edits | low — mechanical | **cheap model OK** |
| Concept page synthesis / merging | high — cross-source judgment | **strong model** |
| Contradiction detection | high — cross-page reasoning | **strong model** |
| Comparison / analysis pages | high — multi-source synthesis | **strong model** |
| Lint triage (what to fix, staleness) | high — judgment | **strong model** |

Regardless of model, **every output must pass `scripts/validate_wiki.py`** — that deterministic guardrail is what keeps quality high when a cheaper model misses a field or a link.
