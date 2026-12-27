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

- **Permission or eligibility.** Name the actor, scope and prerequisites.
  Apply the [linked evidence check](#linked-evidence-for-eligibility-and-restrictions).
  State each independent blocker, its trigger and any required order of
  operations. Saying that restrictions apply leaves the decision incomplete.
  Distinguish request acceptance or validation from the downstream outcome.
- **Lifecycle or change.** Use a [before-and-after answer](#before-and-after-answers)
  when the question asks how a state, rule or documented behavior changes.
  For a comparison without a time dimension, pair the relevant variants directly.
- **Responsibility and effects.** Apply the [formal action check](#formal-actions-and-money-movement)
  when multiple parties can initiate, file, decide or execute different steps.

Read the cited passages in context, including adjacent warnings, lists and
tables. Verify that the answer itself states the decisive qualifications, even
when they also appear in a citation. Omit unrelated details. If a material point
is missing from the summary, consult the relevant full raw under the applicable
route. If the evidence still falls short, say exactly what remains uncertain.
Do this check within the answer pass, without a routine second model call.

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
4. If the page is insufficient or conflicts with other evidence, keep the verified
   evidence and use the standard steps for the gaps. Start there for cross-provider,
   multi-operation, version-comparison and integration questions. SDK and repository
   questions retain the GitHub evidence order below.

## Steps

1. Read the **root** `wiki/index.md` to find the relevant PSP index(es) and cross-cutting pages, then the relevant `wiki/<psp>-index.md` to identify specific source/company/concept pages.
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
