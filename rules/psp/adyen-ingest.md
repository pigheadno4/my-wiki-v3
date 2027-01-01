# Adyen website refreshes

Apply these checks within the approved [website ingestion workflow](../ingest.md#first-pass-completeness).
They do not select pages, authorize an additional round or change the shared
slot budget. Keep the complete current and prior reads, independent first
review, correction budget, fixed audits and expansion, and single writer.

## Before opening the shared pool

For local Codex CLI roles with all evidence supplied, run
`python3 scripts/adyen_refresh.py --check-startup` once in the role working
directory before admission. Use the returned process arguments for every
worker, reviewer, audit and retry. Record the executable, version and
arguments with the other controls. Check that optional plugin, app and
memory startup are disabled for these processes only, that the sandbox is
read-only and that subagents are off. Leave user settings unchanged.
Repeat on configuration change or recovery. An unsupported flag, timeout
or inconsistent feature state blocks admission until resolved. A local
help and feature check cannot test model availability. Keep all transport,
fallback, lease, hold and retry checks for real calls.

### Resolve existing reciprocal rows before dispatch

Freeze the [route checker](../../scripts/adyen_routes.py) with the controls.
Group existing relationships by destination, including secondary links.
Run `resolve_routes(target_path, baseline, baseline_sha256, source_targets)`
once per complete, frozen concept. Record each `Route.packet()` in the
coordinator order with the owner, exact heading, row, line numbers and
hashes. Derive the worker anchor from that row's enclosing heading. A
concept can contain both Sources and Related. A prose mention, prefix
match or code example cannot establish a destination. Handle a genuinely
new relationship through the existing concept decision and review process.

Stop the affected orders on a missing, duplicate, stale or ambiguous entry.
Before dispatch compare the order with the pins. Check the actual returned
suggestion with `route.check(edit)` before review, including any projected
secondary update. On mismatch retain the draft, resolve the coordinator
error and invalidate dependent orders, suggestions and reviews. Keep the
attempt limit. Never send the same broken anchor out for another draft.
Keep independent review of any changed contribution and shared output.

Reconstruct the permitted row replacements with `check_replacements`.
Independently compare the navigation edits with the reconstruction. Review
factual changes separately. Resolve the final rows again against the
approved output hash, checking exact owner, heading, caption and uniqueness
after any line shifts. Verify installed bytes. Keep the original pins and
all review records.

### Verify the rendered evidence

Pin [the dispatch checks](../../scripts/adyen_evidence.py) and the other
Adyen helpers with the campaign controls. Build one `EvidenceIndex` from
the exact manifest jobs, complete captures keyed by `previous` and `raw`,
and frozen earlier chapters. Verify original bytes before decoding. Keep
the full API operation or event, URL case, dated path, headers and digest.
Rebuild on drift. A new owner has one capture. A revision uses earlier
then current. Do not add a raw-only owner to the drafting queue.

Before rendering, persist an ordered list of required owners and dated
passages for each worker, reviewer, audit, combined review and retry.
Use `source` with separately authorized related owners or `combined` with
the pinned contributor order, complete selections and independently prepared
supplement. Freeze the scope and `fingerprint()`. Carry requested evidence
through corrections. A change needs a new order and a recorded reason.
Never derive this list from the rendered message. Include the exact review
order, receipt and answers for source review. For combined review pin the
actual diff, contributions, prior context and dependencies. Retain verified
paired extracts where permitted. Show both dated Raw Sources links when
the chapter excerpt omits them.

Check the original chapter for a claim about the old wiki. Supply the
governing passage with its baseline hash and surrounding qualifications.
For a claim about a different topic's caption include its actual prior row.
For a placement date require the dated addition separately from the raw
capture date. Put required historical material in the checked sections.
Escalate missing authority or narrow the claim through review.

Run `EvidenceOrder.verify` on the final message before admission and send
only those bytes. Save the checked order, message digest and result. Check
every occurrence in order. A missing, extra, swapped, repeated, truncated
or mislabeled required attachment blocks that dispatch. Preserve the bad
packet, repair its assembly and recheck it without altering the candidate.
Keep independent work moving. A call that already ran remains recorded.
An incomplete review cannot authorize promotion. Preserve attempt limits,
replacement authority, distinct sessions and the original failed review.

### Prioritize outstanding contributors

Pin [the contributor queue](../../scripts/adyen_priority.py) with the
approved limit, manifest order, total capture bytes per source and complete
destination lists, including secondary routes. The limit for planning
stays fixed during a fallback. Admission always uses the current shared cap.
Keep corrections, reviews, audits, holds and same-path predecessors ahead of
new work. Under the admission lock call `ContributorQueue.take(eligible)`
only for an available new-source slot. Exclude raw-only and blocked work.

Open the first wave by descending capture bytes. For a destination with at
least half a wave of contributors (rounded up, minimum two), give its
remaining contributors priority once at least half have started and all
remaining ones are eligible. Rotate among groups by least recent promotion.
Break ties by larger group, coverage of multiple such groups, then the
original size order with manifest ties. After at most two promotions take
an ordinary turn. Resume on an ordinary turn. Never reserve a slot for a
future job. Record original rank, actual rank and affected destinations.

On recovery rebuild from valid routes and already opened owners. A start
only affects ordering. Wait for every approved receipt before assembling
the combined page and keep assembly in manifest order. Invalidate affected
work on a changed input. Never use future durations, reviewer outcomes or
the identity of the last finisher for priority.

### Record each completed source review

Use [the coordinator recording helper](../../scripts/adyen_approval.py)
for ordinary, corrected and explicitly authorized replacement full reviews.
Bind `Review.bind` to the verified dispatch, attempt folder, active
reservation and applicable authorization hashes before launching. Persist
the binding with the pending order. A replacement requires its own scope,
the failed verdict and prompt hashes, evidence list and exact unchanged
submission hashes. The binding identifies the actual review path. Do not
replace the failed reviewer file or infer a replacement from a job number.

After the child is reaped and the call result is durable, release the slot
and deliver the completion directly to the single coordinator. Drain ready
completions before optional preparation or polling. Under the state lock
check the reservation, controls, route, evidence and baseline against live
pins, all existing review gates and holds. Call `record` with the current
binding and campaign decision directory. A pending correction, pause,
revocation, drift or incomplete decision cannot become an approval. Keep
the result for recovery. Only the existing independent full approval can
produce an approved record. No automatic content decision or new call.

Record the event once. Queue private contributions for all affected routes
immediately, then release the source reservation. Never wait for unrelated
combined reviews, a manual status pass or a second launch. On restart
reconcile completed calls with pending reservations, recorded decisions,
events and contribution pins. Resume missing work only. An exact duplicate
is idempotent. A different decision requires formal invalidation first.
Do not resurrect a reopened receipt. Keep audit and combined review gates,
the shared slot cap and fallback unchanged.

Record monotonic result, reap, release, approval-ready, decision-written,
contribution-ready and proposal timestamps. Report release-to-record time
for normal and replacement reviews separately. Record blocked time and
its reason. Count intervals with no active calls once. Report time shared
with other calls separately from the delay on the final dependency.

### Prepare each approved contribution

Pin [the preparation helper](../../scripts/adyen_preparation.py) with the
campaign. The coordinator freezes a `Scope` per destination, including
manifest order, baseline, controls and a digest of routes, evidence policy,
related passages and other dependencies. After each independent full approval
verify its decision and hashes, then `prepare` and `stage` its contribution
for each pinned route. Do this locally while other owners finish. Include
the exact proposed row, dated chapter and conflict warning, answer pair,
quotes, reviewer binding and both evidence paths. Select numbered evidence
under the existing policy. Carry open actor questions with their disposition.
Keep the work private and provisional. It grants no dispatch or write authority.
Use `preview` for one current receipt at a time. This helper handles
existing pinned rows. For a genuinely new relationship or a different
receipt format, keep the existing coordinator process until a compatible
route is verified. Never fabricate a previous row or an earlier capture.

On reopening, immediately `discard` that owner on every destination and
invalidate dependent assemblies and reviews. Rebuild from the replacement
full approval. Rebuild the scope on a changed baseline, route, context,
manifest or control. Never reuse an approval on different bytes. At each
attempt rederive live bindings and call `finish` only with every contributor
approved. Expand any requested evidence first. Independently reconstruct
the rows, resolve conflicts across owners and write the combined proposal
in manifest order. Compare the actual diff, dependencies and evidence hashes
again at dispatch. Keep independent combined review, including a changed
source packet with an unchanged diff. No extra model slots or retries.

Record time spent before and after the last approval separately. Distinguish
the time until a proposal exists from local packet preparation, admission
wait and the union of idle intervals. Never subtract their sum from elapsed
time. Only move work that used information available at that point.

## Before a first draft

Verify both capture identities, hashes and dated owner. Build one evidence
index per pair with [the refresh checks](../../scripts/adyen_refresh.py).
Pin this rule, the checker, its qualification rules, the
[consistency checks](../../scripts/adyen_consistency.py),
[claim and caption checks](../../scripts/adyen_claims.py) and the
[original checks](../../scripts/adyen_ingest_checks.py). For an update,
use the manifest's current and prior paths. For a new source, omit the prior
path and leave comparisons out. Respect any approved raw-only disposition.
Include its relevant line numbers and questions in the normal worker order.
Do not supply earlier grades, answer keys or another variant's facts.
Retain source line numbers and exact original text. Rebuild the index when
either capture, scope or checker changes.

1. Identify who acts, the exact field or object, the trigger, required action
   and consequence. Separate a duty to take action from any guaranteed result.
   Check exclusions before applying an exemption. Check each independent
   eligibility condition, including which payment is counted as the first.
2. Test one alternative for each consequential instruction. Contrast an
   initial payment using bank details with a subsequent stored-token payment,
   automatic with manual capture, a user pressing Cancel with a timeout,
   and simulator setup with live acceptance. Check what triggers a billing
   address requirement and which party or identifier determines the country.
3. Separate the expiry of an authorization from a conditional deadline.
   Keep the deadline, object canceled, amount refunded and recipient together.
   Distinguish permission to cancel from an obligation to return funds.
   Name the exact reference field. Confirm that a locator for several SDK
   examples actually covers several examples.
4. Read the new summary, comparison for each date, short route caption and
   each answer separately. Put applicable conditions in every instruction
   that needs them. A historical paragraph cannot supply a missing current
   warning. Keep guide-specific exceptions, unresolved labels and limitations.
   Do not infer new eligibility from a removed restriction.

## Check the two answers independently

Read the fixed questions before drafting. Use each applicable line cue
once in the existing order. The worker and independent reviewer each
check the following against the complete captures.

- Read the current answer alone. Test an excluded case. Verify who acts,
  the exact endpoint, field path or event, scope, sequence, threshold
  direction, trigger and result. Check any stated timing against the
  event that starts the clock. A request, permission or example cannot
  establish completion, a duty or exclusive eligibility.
- Read the comparison alone. Trace each side to its own date and location.
  Spell out the earlier and later instructions, including any unchanged
  condition needed to act. A newly documented example may have been
  possible before. Leave a missing or conflicting rule unresolved.
- Compare both with the chapter, caption, carried history and suggestion.
  If a retained summary misstates the old capture, preserve its date and
  add a visible correction. Keep editing directions out of the warning.
  Record any concept repair as a separate, reviewable contribution.
  Leave the dependency open until the corrected combined page passes.

### Check retained claims against their own evidence

Work from each guide's actual current and earlier text. Keep the first
order compact. Add the history and scope-specific prompts from `hints(retained)`
once, then run the full consistency checks on the submitted claims.
Check the chapter, caption, each answer, dated comparison, carried history
and connected definition separately. A condition present in another
answer, SDK or example cannot clear an omission. Check the lines attached
to that claim, on the correct date, even when a neighboring citation
contains the right instruction. For repeated examples, verify the SDK section
on both dates. If the shared warning is generated from the comparison,
verify the two texts agree before using one finding for both. Inspect any
independently written warning separately.

Test who initiates each action and what changes next. Check a permission
against a requirement, the object canceled against the amount returned,
and an example against the documented field type or exception. If an
older summary was inaccurate on its own date, preserve the historical
record and make the dated correction explicit. A generic statement that
the guide is unchanged cannot correct an earlier overstatement.
In shared review include retained prose alongside changed passages. Bind
each finding to the affected field or paragraph and its supporting guides.
Resolve it there or keep the dependency open through independent combined
review. Record the disposition of additional warnings on accepted work.

### Compare retained instructions before writing either answer

Pass the frozen previous wiki chapter to `hints(retained)`. Use empty text
for a new owner. Bind the questions to the original owner and both raw
hashes. Read the earlier instruction as a reader would have on its date.
Compare it with the evidence on that date, then compare both captures.
Check who acts, the object, trigger, obligation, exception and result.
Inspect the SDK or channel heading, table notes and any examples that
disagree. A fetch date cannot establish the date of a decision or launch.

When the old summary overstates the old guide, keep the original text and
identify the mistaken claim and correction in the visible dated comparison.
Distinguish a correction to the wiki from a change in provider guidance.
Apply the same test to the current chapter and each fixed answer separately.
For example, check whether a transfer failed before saying collateral is
blocked and whether an onboarding rule applies before the first payment.
Keep the condition on the particular instruction it governs. Include
unresolved questions and both locators in the existing full review.

### Compare related claims early

Pin [the cross-page checks](../../scripts/adyen_crosscheck.py). Build
`CrossChecks(index)` once on the frozen evidence. Run `review` on every
draft and correction before independent review. Compare the chapter,
warning, projected captions and each standalone answer against the exact
dated evidence. Verify the warning matches the change. Pass the grouped
questions, affected fields and locations to the same reviewer. Supply
relevant authorized evidence separately and keep the primary quotes tied
to their own source. Check both directions of a transfer, status examples
against requirements, actor and SDK scope, repeated keys in a single
request, variant coverage and qualifications in linked method guides.

As each approved receipt arrives, run `peer_checks` in both directions
with related approved contributors. Bind each comparison to both receipts.
Do not wait for unrelated drafts or use unapproved text as authority.
On reopening discard the affected comparisons on all routes. Repeat on
replacement. At combined review call `combined` for each current contributor
against the actual additions, prior context and historical evidence. Check
the rest of the diff and surviving prose independently, even on a clean
scan. The patterns cover selected cases only. A prompt identifies a
question for review. Preserve each disposition and follow normal correction
rules for factual changes. No automatic rewrite, approval or rejection.

### Decision-changing exceptions

Before drafting, identify the condition under which the overview stops
applying. Compare the operation guide, validation errors, field table and
examples using the same product, channel, date, amount and currency. Verify
each relevant owner independently, including linked authorities outside the
selection. A lookup grants no additional write scope. If a decisive capture
is missing, record the gap and keep the answer conditional.

Use `CrossChecks` on the verified set. Its decision prompts include missing
authority routes. Resolve those routes against the accepted register before
including the passages in a review. Check both sides when minimums conflict.
Retain both dated values and leave actual enforcement open. For splits, separate
explicit instructions from automatic rules and compare changed and unchanged
amounts per channel. For multiple captures, tie the exception to the exact
capture the guide names. A statement about the initial balance cannot establish
what happens after subsequent captures.

Run the same check on each answer, the live paragraph and the shared diff.
Attach the resolution to the reviewed version. Scope historical text by date,
and preserve it when correcting current guidance. Keep reciprocal topic links
in the current section when the topic still applies.

### Check who is named

Pin [the actor checker](../../scripts/adyen_actors.py). Build
`ActorChecks(evidence)` for each pair and include `hints()` with the
original role order. Locate the exact operation, field, variant and dated
passage. Keep the reader, credential holder, scope of settings and party
performing a transaction separate. Preserve any explicitly named party.
Where the passage says “you”, keep that wording or the exact obligation
without allocating it between merchant and platform. Read risk-table cells
and prose warnings even if no schema key exists. Inspect each linked catalog
caption separately, including short labels that omit the original subject.

Check manual capture conditional on automatic capture, the reader's own
tipping app on that terminal, who monitors the Afterpay support address,
and the warning about losses from fraudulent or duplicate unreferenced
refunds. Do not transfer actors from another field or a merchant ID in a
path. Run `draft` on each version, including corrections, over the overview,
details, change, caption and each answer separately. Bind the change to
the rendered warning. Keep each matched field and locator in the independent
review, and verify the prior and current passages separately.

Run `shared_actors` with the participating source slugs and actual diff.
Also check the approved contributions, retained prose and uncited claims
manually, even on an unchanged diff. Check every variant and prior wording
when the automated question refers to several rows. Record a disposition in
the normal review. The patterns cover selected table wording only. A clean
result cannot establish attribution. Reopen a source that needs correction
under the existing limits, preserving the previous decision and its evidence.

### Verify captions before accepting a source

Read the reciprocal caption without its chapter. Attribute conflicts found
by comparing examples to the wiki unless the provider explicitly flags
them. For each action identify the actor, object, channel and lifecycle
stage. Separate initiating a transfer from monitoring its status, setting
up a subscription from charging it and removing an applied schedule from
deleting an account. Use the shorter verified description if a caption
cannot support all of these distinctions.

Pin [the caption checker](../../scripts/adyen_captions.py) with the refresh
checks. For each owner with existing rows, construct `Captions` once from
its indexed evidence, resolved routes and the corresponding frozen concept
lines. Include the prior rows, headings, nearby excerpts and applicable
`hints()` in the original order. Reuse existing context by reference.
For a new placement supply its reviewed insertion point and equivalent
context. A missing or stale existing route still blocks the handoff.

Before independent review call `packet` with every projected edit and the
submitted caption. Bind its proposed text, owner, destination, prior row,
baseline and both dated capture hashes to the order. Run `review` with the
current chapter. Check each rendered row in place as well as alone. Ask what
the merchant requests and where it applies, who operates the device, and
whether an action comes before, during or after authorization. Distinguish
the object being closed from the API used to close it. Check that a product
route or a version-specific fix remains discoverable when shortening a row.
Resolve questions in the existing independent review using that owner's raw.
Keep neighboring text as context only.

Include all verified projections in the first fixed audit, even for a guide
with one primary topic. Stop an incomplete packet before dispatch. Show
existing return links in their actual sections, including carried history.
In combined review resolve each exact approved row again and run `shared`
with its destination and the assembled page lines. Recheck displaced
locators against the cited contribution. Keep substantive changes subject
to full independent review.

Run the caption checks in the source review order and check every projected
row against the same owner and exact caption. At merge time check the actual
added or replaced rows against the contributing slug, including secondary
destinations. A neighboring source cannot validate a caption. Check retained
definitions and newly added warnings together. If shared review challenges
an approved caption, retain the superseded decision, reopen the source within
its existing attempt budget, and recheck each dependent merge with the new
receipt. Count the owner once and record replacement work separately.

## Before review and promotion

Use the checker on the draft fields. Verify 3–5 distinct
verbatim quotations at their original line numbers. Repeated text on different
lines counts once. A failed quotation or identity check blocks that handoff.
Return it under the existing attempt budget. Never change evidence silently.

Render the final candidate before hashing its receipt or asking for review.
The coordinator generates the change callout from the structured change
field with `render_callout`. Emit a bare `>` for a generated empty separator.
Never trim a submitted page or change evidence, Markdown hard breaks, code,
existing blockquotes or history. Check whitespace, links and formatting on
the complete page and proposed edit. Retain the structured input and exact
reviewed bytes. Check the assembled and installed output against that hash.
Any later byte change still requires the applicable independent recheck.

Forward possible semantic omissions with the original evidence in the same
independent full review. Record the field, issue, rule, raw locators and
reviewer's disposition. A flag is a question for the reviewer. A clean scan
cannot approve a draft. Keep the full review of uncued claims. An edit
requires the applicable recheck of the changed source and its dependents.

After assembly, repeat the checks on added or changed claims in the actual
diff, including callouts, captions and tables. Use all relevant approved
contributors. Inspect conflicting guides separately. Repeat independent
semantic review for combined factual changes. Reconstruct mechanical edits,
check final hashes and keep archived approvals tied to their original bytes.

For an approved campaign use `RefreshEvidence(current, previous)` once per
pair. Include `hints(retained)` in the order. Run `quote_errors` and `review_draft`
with the final candidate and pinned concept context. For `review_merge`,
pass every contributing source slug and evidence object, the actual
unified diff, prior concept, related passages and the verified set of
complete numbered pairs in the packet. Compare directly linked claims
against their own evidence. Separately look across the group for conflicting
instructions and omissions, including unchanged definitions. For example,
check enrollment against device registration, the event deadline against
retries and a product overview against its repayment instructions.

If only one source supports a combined change, verify its complete numbered
pair is available on the first review, including large tables. Bind its
digest to the packet. If the pair cannot fit, provide verified access to
both complete captures and require confirmation of the full read. Leave
the review open if evidence is incomplete. For multiple guides include the
matched passages side by side with both dates, locations and dependencies.
Expand to complete evidence when necessary. Group repeated prompts and
keep each disposition in the existing reason or required changes.

For a single order, the base checks are available below. Run the actor
and reciprocal caption checks separately as described above.

```sh
python3 scripts/adyen_refresh.py "$current" --previous "$prior" --retained "$previous_chapter"
python3 scripts/adyen_refresh.py "$current" --previous "$prior" --retained "$previous_chapter" --draft "$draft" --page "$candidate" --concept "$baseline"
```

The draft is the worker's structured JSON with overview, details, change,
caption, two answers and located quotations. Use the combined Python
interface for merge checks so sibling guides remain visible together.

## Measuring a replay

Scan every saved attempt before scoring against the held-out review records.
Report separately the number of affected sources, review reports, individual
changes, mechanical failures, merge issues and extra prompts on accepted
work. Preserve all original decisions. Separate measured local cost from
model timings. Removing a retry is a scenario, never a measured saving.
Count a report as flagged early only for a matching issue in the affected
field or evidence packet. Distinguish partial coverage from all requested
changes, and check clearance on the approved input or combined repair.
Replaying a stored verdict verifies retention only. Keep those results
separate from early flags. Never transfer a saved approval to new bytes.

For route checks distinguish the pre-dispatch heading mismatch, rejected
suggestions and later independent placement evidence. Count every affected
field in a multi-part correction. Verify the controls against their saved
orders, record unmatched prompts and disclose use of known examples in
rule development. Use the union of measured call intervals. Model only
the idle portion of a routing pause as removable, keep overlapping calls
and retries, and charge the incremental local checks separately.

For queue changes compare both policies on the same dependency graph,
slot cap, recorded durations and preparation delays. Keep every retry,
audit, reopening and combined return in the primary comparison. Show the
simulation's baseline error against live time. Report any avoided calls in
a separate scenario only. Verify each original request and its subsequent
decision, plus the exact reviewed questions, answers and evidence bindings.
