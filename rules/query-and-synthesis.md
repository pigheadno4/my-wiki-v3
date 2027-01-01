# Rule: Answer a query → comparison / analysis

> This rule governs answering questions and filing the result as a comparison or analysis page. You arrived here from the CLAUDE.md Workflow Index.

Choose the evidence route before reading summaries. For a precise question about
one indexed API operation or object, use [direct API lookup](#direct-api-lookup).
For broader questions, follow the [standard steps](#steps) below. Apply the
[completeness check](#answer-completeness) to both routes before answering.

## Answer completeness

Give the direct answer first. In the same reading pass, check each part of the
question against the evidence. Include every condition that could change what
the reader can do or what result to expect. A simple lookup may need only one
sentence. Let consequential conditions take precedence over a length preference.

**Select checks by the decision.** Identify the requested action, object,
stage and variant. Apply each check below only if the question asks about
it or omitting it could change the answer. Include implicit blockers and
conflicting evidence. Stop expanding a branch once the decision, conditions,
proof and material uncertainty are covered. Reuse a verified passage for
the same scope. Do not follow an adjacent lifecycle or enumerate unrelated
fields just because they occur on the page. This limits follow-up searches
and answer length. It never shortens a required full read.

- **Permission or eligibility.** Name the actor, scope and prerequisites.
  Apply the [linked evidence check](#linked-evidence-for-eligibility-and-restrictions).
  State each independent blocker, its trigger and any required order of
  operations. Saying that restrictions apply leaves the decision incomplete.
  Distinguish request acceptance or validation from the downstream outcome.
- **Lifecycle or change.** Use a [before-and-after answer](#before-and-after-answers)
  when the question asks how a state, rule or documented behavior changes.
  For a comparison without a time dimension, pair the relevant variants directly.
  Verify the timing of each side effect independently. A question's wording
  or a button's purpose cannot establish whether a shared object changes
  during setup, interaction or completion. Check the exact SDK implementation
  when a version and snapshot are in scope. Otherwise state the documented
  effect, any unknown timing and the consequence for shared state.
- **Responsibility and effects.** Apply the [formal action check](#formal-actions-and-money-movement)
  when multiple parties can initiate, file, decide or execute different steps.
- **Proof of an outcome.** If the question asks how to confirm a result
  or an action depends on whether the result occurred,
  give the positive check. Identify the authoritative event, record or
  lookup, the identifiers that tie it to the original request and affected
  object, and the field and value that establish success or failure.
  Explain which stage that proves and any further action required in the
  requested flow. If the operation only documents a request or resource
  state, look up the matching result guide in the same pass. Cite both.
  If proof remains undocumented, say which step cannot be verified.
- **Required fields.** When asked for a payload, field requirement or
  condition that changes the requested operation or flow, read the
  required flags, field descriptions, nested objects and adjacent notes
  together. Check for conditional requirements even on optional rows.
  State the field path, trigger and required value or contents when
  specified. Separate unconditional fields from conditional ones. Check
  each step independently, including continuation requests. A field
  mentioned at initiation or present in a sample cannot establish its
  status at the next step. Flag conflicts between examples and the schema.

Read the cited passages in context, including adjacent warnings, lists and
tables. Verify that the answer itself states the decisive qualifications, even
when they also appear in a citation. Omit unrelated details. If a material point
is missing from the summary, consult the relevant full raw under the applicable
route. If the evidence still falls short, say exactly what remains uncertain.
Do this check within the answer pass, without a routine second model call.

Read the answer once without its notes. For every part of the question,
locate the decision, its condition and any material uncertainty in that text.
A citation or a separate gaps field cannot carry a missing qualification.
When asked **which changes, inputs or events cause an outcome**, check what
the source actually enumerates. A list of failure examples or checks shows
possible problems. It cannot supply a complete mapping from individual
edits to automatic outcomes. If the mapping is missing, **say in the answer
which effect cannot be predicted for an individual change**, next to the
examples. Give the supported way to check the result. Distinguish a possible
recheck from a guaranteed loss of eligibility. Preserve explicit rules where
they exist.

Before sending, compare each material gap against the actual answer sentence
that conveys it. If no sentence does, add the qualification and its evidence
now. In a structured answer write the answer first, then record any material
limit in notes by copying the relevant sentence from the answer. Reserve
other notes for retrieval diagnostics. Run this within the original pass.

Distinguish a flow prerequisite from a field on the exact operation and name
the request or object that owns it. An absent field or mapping leaves its
behavior unestablished. An instruction addressed to “you” cannot identify
a liable business party from a path, role or setting alone.

Compare a consequential overview value with the matching operation and error
guide. If they disagree, retain each dated value and explain what cannot be
determined. For lifecycle exceptions specify the triggering step, amount,
channel and fallback. Avoid extrapolating a first-step exception to later steps.

### Linked evidence for eligibility and restrictions

For a standard lookup, before the first answer call, check the source
paragraphs that qualify availability, prerequisites, currency, limits or
exceptions. Follow their supporting links. Include restrictions that change
the answer even when the question omits the word “eligibility”. Keep the
direct API shortcut when the verified reference fully answers the question.

For PayPal portal guides use [`linked_guides`](../scripts/paypal_query_evidence.py)
with the trusted inventory for the selected date, language and variant.
Use the question and qualifying paragraphs to select factual links. Add
known dependencies explicitly. Resolve aliases and headings to one verified
owner. Check canonical URL, capture date, path, ownership and hashes.
Use [selective evidence](#select-paypal-supporting-evidence) to assemble
the first order. Follow additional material dependencies as needed with
cycle detection. Skip navigation links.

Attribute each restriction to the passage establishing it. A sample currency
cannot establish eligibility. The December 2026 Venmo payouts guide states
US availability. Its linked Payouts overview supplies the USD-only condition.
Keep different editions, SDKs and conflicting channel instructions distinct.

On a missing, ambiguous or stale match, stop automatic inclusion and follow
the standard evidence search for that gap. Disclose unresolved points.
Reverify the order before dispatch. Use a targeted follow-up only for
a remaining material gap.

### Select PayPal supporting evidence

Use [`select_links` and `assemble`](../scripts/paypal_selective_evidence.py).
Keep the primary guide, complete current and comparison captures, explicitly
required authorities and original supplements. Treat a keyword as a search
cue. Review each link against the exact question, including qualifications
that affect the answer even when the question omits them.

1. Default to the full linked source and dated raw. Keep both for
   explicit authorities, conflicts, version comparisons, ambiguous scope,
   heading-specific links and any requirement with unresolved context.
   Keep the verified formal-action overview and all necessary channel
   guidance. Never omit a restriction to meet a size target.
2. A coordinator may mark a supporting summary redundant after checking
   that its full linked raw alone establishes the required fact in context
   and that no warning, exception or historical comparison would be lost.
   Include the entire raw and pin the relevant lines. Do not substitute a
   summary or excerpt for a required raw read.
3. Reuse an already included complete capture for a redundant supporting
   fact only after verifying the same operation, actor, scope, date, version
   and exceptions in both complete documents. Require the identical rule at
   both pinned locations. Keep both identities in the ledger. Cite the
   document actually supplied. If the question asks for the specific
   authority or its interpretation, include it in full.
4. Bind each assessment to the exact questions, primary, linked claim,
   authorities, dated hashes, locators and rationale. Reuse only reviewed
   dependencies in the same scope. Never choose omissions from saved
   answer grades. Union requirements across the order. A single request for
   a full pair retains both files. Recheck the selected bytes before
   dispatch. On stale proof, missing coverage or a different question,
   rebuild from full verified evidence. Resolve identity problems through
   the standard search. Record input bytes and missing-evidence follow-ups.

### Before-and-after answers

Make both sides visible in the answer. For one transition, use a short
“Before … After …” sentence naming the trigger. When groups or outcomes differ,
use one bullet or table row per affected group with **Before**, **After** and
**Effect**. Cite the evidence for both sides. Keep simple lookups direct.

- **Lifecycle.** Start with who could do what in the prior state, including
  restrictions already in force for each affected subtype. Name the event,
  resulting state and which actions become available, stay blocked or become
  irreversible. Show where success, failure, partial completion or an exception
  leaves the object, including paths that leave its state unchanged.
- **Change over time.** Label the dates or versions. Pair each relevant old
  value with its new value for the same group or method. Check the adjacent
  tables for additions, removals, exclusions and unchanged limits. Give concrete
  changes to ranges or lists and a precise locator for long lists. Explain how
  each affects eligibility or outcomes separately from request validation.
  If either side is undocumented, say which one. A later omission alone cannot
  establish a change in behavior.

### Formal actions and money movement

Separate the initial request or challenge from the formal action and any
later decision. Identify who performs each relevant step and where it is
recorded. State what happens immediately to the payment, then whose funds
move, in what order and which fees apply to each party. Keep different
balances and exceptions distinct. Cite the passages that establish the
actors and effects. Avoid inferring a formal actor from shorthand such as
“initiates”, a timing table or the party that ultimately decides the case.

When asked who performs a formal financial action, verify the sequence
against the full dated primary page even if the summary appears sufficient.
A verified direct API read that covers the action already satisfies this check.

For a standard lookup, identify the relevant overview **before the first
answer call**. Require one matching provider, topic, date, version, language
and variant. Verify the canonical URL, raw path, capture date and SHA-256
against the accepted snapshot. Include the complete verified overview
alongside the selected summaries and lifecycle guidance in that first call.
Read the opening paragraphs and the rest of the page in context. Cite the
dated raw passages for the formal step and its effects, and cite any
additional qualifications where documented.

Finish in one call when the evidence is sufficient and the citations check
out. If the match is missing, ambiguous or stale, exclude unverified material
and follow the standard evidence search. If a conflict, unsupported claim or
missing citation remains, use a targeted follow-up for that gap. State any
remaining uncertainty. Do not repeat a successful read of the same overview.

## Direct API lookup

1. Use the provider's applicable website API index. A canonical documentation URL,
   an exact reference title, or an unambiguous resource and operation can identify
   the page. Respect the requested date, API version, language, platform and query
   variants. An example version header cannot establish the page's version.
2. Require one matching identity and a verified snapshot. Check the canonical URL,
   date, raw path and SHA-256 against the accepted capture. If the index is missing,
   ambiguous, stale or inconsistent, return to the standard steps. Exclude suspect
   entries and disclose any remaining gap.
3. Read the entire verified raw page and answer in one pass. Skip the catalog,
   summary search and general raw sweep when this page fully answers the question.
   Include applicable restrictions, prerequisites and exceptions. Cite the dated
   raw file and the supporting section or lines. Only the underlying page supplies
   factual evidence. A lookup never triggers drafting or promotion.
4. Apply the [decision checks](#answer-completeness). For a question about
   what can be written, stop when the verified operation settles that issue.
   For proof of a downstream result, also check what positively establishes
   it. If the operation is insufficient, search only for the missing proof.
   If the page is insufficient or conflicts with other evidence, keep the verified
   evidence and use the standard steps for the gaps. Start there for cross-provider,
   multi-operation, version-comparison and integration questions. SDK and repository
   questions retain the GitHub evidence order below.

## Adyen catalog search

Keep the direct API route for a known operation. For standard Adyen discovery
read the root index, then use `python3 -B scripts/wiki_catalog_search.py adyen
--multi --show-raw --stdin` from the wiki root. Send a related group together,
one question or phrase per line. The process indexes the provider catalog,
wiki titles and current source prose once. Rebuild after wiki changes.
For a single title or short phrase omit `--multi`. Use `--catalog-only`
for a plain catalog comparison.

Include the product, channel or integration, operation and any named fields
in focused searches. For comparisons search each side separately in the same
batch. Route preferences preserve competing variants. Inspect the dated
owners, linked instructions and unlinked raw evidence. A rank cannot prove
coverage. Validate canonical identity, version, date and accepted digest
before relying on a capture. When results are missing or ambiguous, inspect
the provider index and search raw paths directly.

## PayPal and Braintree catalog search

For standard questions, use [catalog search](../scripts/wiki_catalog_search.py)
after choosing the provider. Search multiple related phrases in one invocation.
Include the product, operation and any explicit SDK, platform or version.
Keep different providers separate. For example, from the repository root run

```sh
python3 scripts/wiki_catalog_search.py braintree "PayPal checkout iOS v7" "Pay Later iOS v7"
python3 scripts/wiki_catalog_search.py paypal "Venmo purchase later v6" "Venmo vault server"
```

The search ranks catalog slugs, captions and the first available top-level
heading in the primary Markdown capture. It favors a single requested SDK
or version in the route. Missing headings retain the catalog entry. These
are navigation hints only. Check the actual provider, operation, actor,
country, date, variant and evidence owner before relying on a match.
For a specific reference, keep the direct lookup above. A raw-only hit
needs the same identity, integrity and complete-read checks.

### Questions that need several sources

For multi-part questions, search the whole question **and** a short phrase
for each distinct authority in the same call. Include the relevant actor,
channel, version or date on each side. Pair the main action with its
prerequisite, exception or downstream state. Use `--multi` for this pass.
It adds source prose and direct-page text to the catalog signals. Keep
the ordinary ranking for a known title or SDK route. For example,

```sh
python3 scripts/wiki_catalog_search.py both --multi --show-raw \
  "Does checkout approval mean the transaction was captured?" \
  "GraphQL authorize PayPal account" "Platforms order capture status"
python3 scripts/wiki_catalog_search.py paypal --multi --stdin < questions.txt
```

Use `both` only when both providers matter or the provider is uncertain.
Results are ranked separately for each provider and input. `--stdin` takes
one question or focused phrase per line. `--show-raw` lists local candidates
in source order. A path or ranking alone cannot verify identity, date,
integrity or relevance. Keep GitHub evidence on its own route.

1. Map each requested fact to an authority. Inspect the leading matches
   together. Check the specific guide and the governing overview, linked
   restrictions, and older or competing versions whenever applicable.
   A top-five result is a starting point. Never close an uncovered part
   because another part has many hits.
2. In a batch, group the index checks and unlinked raw filename sweeps.
   Read each required source and verified capture in full once per context.
   Reuse a read only for the same path, hash and scope. Keep separate
   citations for each claim. Distinct versions, actors and channels still
   require their own checks. Apply the linked evidence rules above.
3. For any remaining gap, go straight to the missing route, exact field,
   linked authority or conflicting passage. Avoid repeating a broad search
   or rereading settled evidence. Finish once the completeness check passes
   or the remaining uncertainty can be stated precisely. Never truncate a
   required read to meet a latency target.

For ambiguous results, a missing expected route or an apparent contradiction,
try `--catalog-only` and the standard index and raw search. A ranking
cannot establish availability or justify omitting a material qualification.
Check older summary claims against the dated, most specific applicable
guide. Verify origin versus destination, permission versus requirement,
cancelable versus final state, measurement period and what a count measures.
Label historical differences and open conflicts. Do not infer a loss of
support from a shorter list or a less precise later description.

## Per-question timing

In timed query runs, keep a separate interval log keyed by reader and
question ID. Use a monotonic clock in each reader and UTC for cross-reader
start and finish. Record start and stop at the following boundaries, including
additional passes. Use the same reader session for all three.

1. **Discovery** covers route selection, catalog search and finding owners.
2. **Evidence** covers identity and hash checks, reading the selected
   evidence, resolving conflicts and checking locators.
3. **Answer** covers writing, the selected completeness checks and saving
   the response. Charge renewed retrieval to discovery or evidence.

Record a shared search or read once with its participating IDs. Keep shared
time, waiting and unmeasured gaps separate. If stages overlap, use the union
of their intervals for elapsed work. Note a verified reuse, a skipped step
or missing timing explicitly. Never turn a group total or shared interval
into measured question latency. Keep timing outside the first answer and
review schemas. For comparisons hold reader assignments fixed and report
the slowest questions and stages alongside answer quality, group windows
and start spread. Preserve earlier results without inventing missing times.

## Balancing independent query batches

For approved parallel benchmarks, keep the original question IDs, wording,
reader limit and group size. Hold separate regression sets out of the main
timing and score. When questions can be reassigned, balance individual
questions before dispatch instead of only changing the start order of
existing groups.

1. Use [the batch planner](../scripts/query_batches.py) with timing and
   aggregate workload data only. Prefer measured per-question durations.
   If only group times exist, apportion each group's elapsed time by the
   number and size of distinct dated files consulted for each question.
   These are estimates. With no timing history, use comparable workload
   units across the whole set, such as the number of requested comparisons.
   Keep target routes, grades, prior answers and evidence text out of the
   planner. Freeze the schedule before starting readers.
2. Place the most expensive remaining question in the lightest group with
   space. Start the heaviest groups first. Give each reader only the assigned
   question IDs, texts and shared instructions. Group searches within each
   reader, retain the full evidence checks, and never split a single answer
   across readers. Run a separate regression group in a free slot.
3. Verify exact assignment once per question and keep first answers. Compare
   quality by question ID across runs. Record start spread, elapsed window,
   slowest and median group, and summed reader time. Compare entire groups
   only when membership is unchanged. Do not interpret estimated weights or
   an average over a group as observed per-question latency.

## Steps

1. Read the **root** `wiki/index.md` to find the relevant PSP index(es) and cross-cutting pages, then the relevant `wiki/<psp>-index.md` to identify specific source/company/concept pages.
   For PayPal and Braintree, use the [ranked catalog](#paypal-and-braintree-catalog-search)
   to locate the specific guides in this step.
2. Read the relevant wiki source/company/concept pages.

   **Concept page trust rule**: treat concept pages as a fast index, not a source of truth. Concept pages summarize and can drift from the raw content over time. If a query asks for specific values (API limits, error codes, field names, exact timelines, endpoint paths), always verify against the raw file or source page summary — do not cite concept page values as final answers without verification. Use concept pages to identify *which* source pages to read next.

3. **Deep dive into raw files when needed**: if the source summary lacks sufficient detail, consult both its factual evidence (`raw_files:` frontmatter and `## Raw Sources`) and its navigation-only `## Related raw API references`. Read the relevant raw file completely for the full original content. Raw files are the source of truth; a related raw reference is not evidence until it has been read.

   Check the provider's API index for relevant unlinked references. Apply the
   same identity, full-read and citation checks as in direct API lookup.

   **Triggers for raw file deep dive**:
   - Formal financial responsibility or a summary that collapses distinct actors, events or balance movements
   - Query asks for specific code samples, exact parameters, limits, or edge cases not in the summary
   - Summary uses vague language (e.g., "supports multiple methods") but query asks for the exact list
   - Query asks about testing/sandbox details often omitted from summaries
   - Two wiki pages contradict each other — raw file is the tiebreaker

   **For GitHub repository sources**, identify the repository and package before interpreting a version. Follow this evidence routing:

   | Query | Required evidence order |
   | --- | --- |
   | Current integration or API behavior | cumulative source page → latest exact-SHA snapshot when implementation detail is needed |
   | Latest change or new feature | source page → repository changelog → linked release notes, comparison, and snapshot |
   | Version-specific behavior | repository changelog → exact package-qualified release record → linked SHA snapshot |
   | Upgrade or version comparison | both changelog entries → package comparison → both exact-SHA snapshots |
   | Deep source question | exact-SHA source capsule and assigned source files; never the changelog summary alone |
   | Historical behavior | historical source-page version section → changelog entry → exact release record and snapshot |

   Read every selected evidence file in full. If the capsule does not contain enough source to answer a deep question, record the evidence gap and run a separately approved exact-SHA supplemental collection:

   ```bash
   python3 scripts/collect_github_repos.py supplement --repo <owner/repo> --sha <full-sha> --path <repo-relative-path>
   ```

   Repeat `--path` for multiple explicitly approved files. The supplement is a new immutable addition; never modify an accepted snapshot or legacy raw file.

   Search a related repository only when the documented responsibility boundary requires it. Name the different repository and evidence authority in the answer. Label default-branch or untagged SHA evidence as unreleased.

4. **Sweep unlinked and related raw files**: grep `raw/` for filenames matching the query topic and inspect relevant `## Related raw API references`. Read a relevant unlinked or related raw page completely when the query needs it. Answering from raw does not itself authorize a source-page write. When the raw contributes reusable knowledge, an important boundary, or repeated query value, recommend promotion; ingest begins only after approval.
5. Cite the wiki pages used with `[[wikilinks]]`. For claims from raw evidence,
   cite the dated raw file and supporting section or lines directly.
6. **Offer to file the answer** if it meets any of these criteria:
   - **Comparison**: answer compares two or more platforms/products → offer to file as a **comparison page** in `wiki/comparisons/`.
   - **Cross-cutting**: answer synthesizes 3+ source pages into a unified view → offer to file as an **analysis page** in `wiki/analyses/`.
   - **Reusable reference**: answer produces a table, guide, or checklist others would reference → offer to file as an **analysis page**.
   - User explicitly requests a filed page.

   If filing, update `wiki/index.md` (comparisons and analyses are cross-cutting → root index) and cross-link from the relevant `wiki/<psp>-index.md`; append to `wiki/log.md`.

## Example walkthrough

User asks: *"What are Stripe's chargeback fees compared to Adyen's?"*

1. Root `index.md` → `stripe-index.md` + `adyen-index.md` → find `source-stripe-pricing-overview.md` and `source-adyen-pricing-overview.md`.
2. Source pages mention chargeback fees but lack exact amounts or edge cases.
3. **Deep dive triggered** (query asks for specifics) → `raw_files:` → read the corresponding raw files → find exact fee schedules.
4. Sweep `raw/` and related raw references for other files mentioning "chargeback" — find an unlinked raw file, read it completely, and use it to answer without creating a source automatically.
5. Synthesize → return a comparison table with `[[wikilinks]]`; separately recommend source promotion if the raw contribution is reusable or repeatedly valuable.
6. Offer to file as a **comparison page** (`wiki/comparisons/stripe-vs-adyen-chargeback-fees.md`) — answer compares two platforms on a specific dimension. Any recommended raw-to-source promotion still requires separate approval.
