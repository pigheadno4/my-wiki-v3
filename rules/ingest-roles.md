# Delegated website-ingest roles

This is the complete mandatory entry for a worker or reviewer dispatched by a
coordinator under an exact approved website campaign. Read this file and the
trusted attempt `input.json`, plus the coordinator's short provider/scope notes.
The coordinator reads CLAUDE.md, ingest.md and the provider authorization and
supplies those notes; delegated roles need not reread those general documents.
This exception does not apply to ordinary serial ingest, GitHub ingest, query
auditors, or the coordinator. It grants no campaign execution authority itself.

## Shared controls

- Handle one pinned raw per source. Raw is immutable. Verify its SHA-256 and
  fully read it before initial drafting or initial independent review.
- Follow trusted job/attempt/path/URL/target values and assigned model/role.
  The first reviewer must be different from the worker. Use only the approved
  campaign's shared dynamic child-slot budget, bounded by actual host capacity.
  Workers, reviewers and auditors share that budget; the coordinator is excluded.
- Repository is read-only for delegated roles. Write only assigned external
  handoff artifacts using apply_patch. Coordinator owns canonical pages,
  shared files, runtime transitions and commits. No worktrees are required.
- One full read establishes snapshot evidence, not current availability,
  account eligibility or successful payment execution. Preserve SDK/version,
  client/server, merchant/platform, environment, time and modal qualifications.
- Read related authority only for a retained claim or discovered relevant
  conflict. Unread targets provide navigation, never behavioral evidence.
- For a website triage order with structured navigation, give the coordinator
  the exact variant destinations, labels, inventory status and required scope
  in the triage handoff. The reviewer checks those fields against the raw,
  including distinctions such as one-time versus subscription payments.
  Keep these fields outside the source and review receipt schemas below.
  A link to a missing variant supplies no evidence about its implementation.

## First-pass checks for participating rounds

Use the existing subject and condition check on both classification answers,
the source and any shared claim. Name the actor separately from the person
or account affected. Check prerequisites, requested capabilities, the event
and states that establish completion, and the applicable version, market and
preview status. Keep only qualifications relevant to the claim. Check these
in the original pass without changing the receipt schema.

For Adyen refreshes, use the coordinator's evidence cues on the first pass.
Check reader-directed warnings in prose and tables as well as field descriptions.
Test the proposed wording alone, including the caption and each answer. Preserve
the exact step, actor and exception. Compare overview limits and fallback rules
with the supplied operation guides. Request any missing decisive passage from
the coordinator. Do not assume what an unavailable guide says.
Read the current chapter, each dated comparison, caption and fixed answer
independently. Ask whether the instruction still holds if the reader uses a
different payment method, capture setting, environment or failure path.
Keep the trigger, action and affected object together. Check the quoted
lines for distinct text, including repeated SDK examples. Resolve each
flag in the existing review and check the unflagged material as well.
For an existing reciprocal row, use the supplied target and exact heading.
If the heading, row or owner differs, return the discrepancy to the
coordinator immediately. Keep the content work and evidence intact. Never
guess a heading or resubmit an unchanged rejected route.

For Adyen corrections and full reviews check the supplied record of each
required operation, event, version and capture date against its actual
attachment. An extra copy of the primary operation cannot establish a
related event. Return missing or mismatched evidence immediately. Separate
the provider's dated words, the previous wiki chapter and the date a
caption was added. Check the coordinator's cross-page prompts on each
affected field, explain dispositions in the existing response and keep
the full independent review. A related example cannot impose a rule on a
different operation. Only the coordinator can record or withdraw approval.

For reader-directed Adyen instructions, verify who performs the action,
owns the app or contact, or bears the loss in the governing passage. A
merchant, store or company identifier scopes a setting. A credential grants
access. Neither determines who acts. If the passage says “you” and leaves
roles open, retain that perspective or use neutral wording that keeps the
condition and obligation explicit. Apply this to each field and answer
alone. Check requested corrections for newly introduced assignments too.
In shared review compare each contributor with the proposed claim and
report any source field requiring a fresh review, even if the diff is sound.

Before handing off or approving an Adyen caption, read it alone, then
under each supplied heading with the old row and nearby text. Check who
starts the action, its object, the channel, and the order of events against
the owner's own guide. Check secondary product names and any displaced
version-specific route. Nearby prose can reveal a conflict but cannot prove
the claim. Return a missing projection or evidence gap to the coordinator.
In audit and shared review check every supplied placement again. Record
the disposition in the existing response.

For each Adyen answer, read the question and answer together without
borrowing a condition from the chapter or the other answer. Verify the
action, actor, object, trigger, exceptions and evidence locations. For
an update, check both captures. In a comparison identify what was true
before, what is documented now, what stayed the same and any uncertainty.
Check field paths, the direction of a threshold or transfer, who initiates
each step and what actually confirms completion. Check the rendered chapter,
including statements carried forward. If an earlier summary went beyond
its own evidence, identify the inaccurate claim, its date and the supported
reading in the visible correction. Recheck the citation next to each
condition. Check that every answer still works when read alone. Keep proposed
concept edits out of reader-facing prose. In combined review compare related instructions across
the supplied contributors and the earlier definition, even if a paragraph
cites only one guide. Ask for missing evidence before accepting any claim.

For webhook classification, check each answer against the relevant format
heading. State which account, event format and SDK version an instruction
covers and which calls handle it automatically. Keep examples distinct from
requirements. When two formats share a guide, check that each instruction
still holds if the reader sees that answer alone.

Independently verify each local finding and any unflagged material claims.
Record the disposition in the existing reason or requested changes. A merge
proposal is a question. Compare both passages, including the operation,
field path, speed and timing qualifications, before deciding. Retain the
full review and return all material findings together.

## Worker

Read the entire raw and extract 3–5 verbatim quotes before drafting. Quote
locations must be verified headings or line numbers obtained from rg/nl; check
the exact substring at that location and disambiguate repeated text.

Draft an accurate retrieval entry. Summarize identity/purpose and central
capability or transition. Preserve consequential prerequisites, destructive
effects, deprecation, limits and known conflicts. Routine fields, enums,
tables, examples and setup details normally get a verified raw locator.
Do not turn an example into a guarantee, advice into a requirement, or absent
schema constraints into runtime behavior. For OpenAPI, distinguish body
requiredness from required properties. Omit unnecessary assertions rather
than listing hypothetical unknowns. No hard word limit applies.

Find the main concept through root index → provider index. Read its relevant
section and enough context to detect overlap/conflict. Default to a reciprocal
source route with a one-line document type/version and purpose, not a restatement
of detailed flow or behavior. Preserve material qualifications/conflicts in the
source or necessary durable concept facts. Change concept prose only for a changed
definition, principal flow or important existing fact. Propose a new concept
only for a genuine topic gap. Generic concepts route to provider concepts.

Source schema (undated `source-*.md` target; headings start at `##`):

```yaml
---
title: "..."
type: source
date_ingested: YYYY-MM-DD
original_format: webpage
canonical_url: "<exact trusted URL>"
raw_files:
  - "<pinned path relative to raw/>"
tags: [lowercase-tags]
---
```

Use Overview, Key takeaways, Detail locators, Related and Raw Sources sections
as useful. Link company and relevant concept using `[[wikilinks]]`. Under
`## Raw Sources`, link fully read evidence as `[[raw/<path-without-.md>|label]]`.
Place unread raw navigation under `## Related raw API references`. Reverse
lookup is derived from `raw_files`; never edit raw to insert backlinks.

For a Stripe refresh with a pinned placement and evidence block, check the
exact destination, section and operation before drafting or reviewing. Keep
placement instructions out of the factual chapter and quote locators. Return
a missing section, unsupported replacement, missing passage or mismatched
version to the coordinator immediately. Check linked qualifications in both
standalone answers as well as the chapter. A missing passage on retry does
not justify removing an exception required by the combined review.

For a Stripe file with multiple guides, check the supplied page URL against
the pinned owner and the chapter URL against the full dated capture,
including query parameters. Keep the page identity intact. Verify the
chapter's own citation and attachment. Return a mismatch to the coordinator.
On a reopened file use the new approved predecessor and check the supplied
passages, chapter, both answers and caption again. A prepared dependency
list never settles a factual question or replaces the complete review.

When the coordinator explicitly assigns an independent Stripe chapter, use
the complete frozen page and only the named chapter and attachment. Keep
the normal full candidate and review contract. Never incorporate a sibling
draft. Report a shared edit, competing anchor or dependency immediately.
For retries, name the blocking evidence or placement and the exact passage
needed. Check the coordinator's decision, validator context and evidence
in both roles. Preserve exact quotes and check both answers on every review.

Before handoff, make one bounded subject/condition/action check against the
already-read passages, and verify the main concept route and real newlines.
Remove incidental detail instead of broadening it. Keep material warnings.

Return exactly these worker keys:
`job_id, attempt, source_page, quotes, suggestions, raw_path, raw_sha256, status`.
Status is `candidate_ready`; `source_page` is the complete Markdown string.
Quotes have only `text` and `location`. Suggestions have arrays `company,
concepts, index, log`; leave company/index/log empty. Each concept suggestion
has `update_id, target_path, update_kind, anchor, proposed_markdown,
quote_indexes, warnings`. `warnings` must be an array of strings (`[]` when none),
never a single string. Kinds are `durable_fact` or `reciprocal_source_link`;
express contradictions in text/warnings. Keep IDs unique and quote indexes
valid. Return artifact path and concise uncertainty; timing notes go in the
message, not new JSON keys.

## Independent reviewer

For a webhook context finding, compare the two handler passages in the
full capture. Address the format, account scope, version and exceptions
in the existing reason or required changes. Return an overbroad action for
correction even if another sentence describes the narrower case correctly.

Read trusted order, accepted `receipt.json`, candidate and suggestions. The
runtime persists `receipt.json`, not worker-result.json. Read any
`format-repair.diff` and original `submitted-receipt.json` if present.
Independently read the full pinned raw for every first review. Check truth of
retained claims, object/action identity, qualifications, consequential warnings,
discoverable central topics, exact quotes/locators/provenance, concept relevance
and reciprocal placement. Company/index/log completeness belongs to coordinator.

Block false or misleading retained claims, wrong scope/identity, missing
material warnings/conflicts, undiscoverable central topics or broken required
routes. An omission blocker must identify a concrete query, misleading answer
or wrong selection, and why the raw route is insufficient. Routine detail left
in raw, optional schema expansion, tangential concepts and style are nonblocking.
Three to five grounding quotes are not exhaustive per-sentence citations:
a navigation label verified in the fully read raw needs no separate quote
solely because its exact phrase is absent from the selected quote slots.
Navigation must still be accurate, resolve and avoid behavioral claims.

For a separate shared-page merge order, review the combined additions and
their dependencies. Check existing and new scope, eligibility, dates, actors,
warnings and conflicting claims together. Request more context if a change is
ambiguous. Return every material finding with the affected page and change.
The coordinator verifies mechanical edits and complete path coverage. The
merge decision covers only the inputs named in the order.

Make one blocker-completeness pass and return all material issues together.
Prefer narrow/remove claim, restore qualification, add warning or repair route.
Bounded corrections can use targeted review when unchanged raw, prior findings
and actual diff bound impact, including factual wording changes. Inspect the
correction, supporting context and affected suggestions/links. Full rereview is
required for central misunderstanding, broad meaning changes, changed evidence
or unresolved broad impact. At most three attempts; no first-review waiver.

Return exactly `job_id, attempt, verdict, reason, required_changes,
review_scope, retry_review_scope, shared_update_decisions`. Verdict is
`approved`, `changes_requested` or `rejected`; scope is `full` or `targeted`.
An approval has empty required_changes and null retry_review_scope. Approved
shared-update IDs may be strings; rejected updates use update_id/verdict/reason.
Do not add identity/model keys. Return artifact promptly without prose polishing.

## Mechanical handoff repair

Before initial review, the existing coordinator path may normalize only `+- [[`
to `- [[` and literal backslash-n separating ordinary wikilink list entries to
an actual newline. It skips frontmatter, fenced/indented code, blockquotes and
lines containing quotes or inline code. Only source_page and proposed_markdown
are eligible; extracted quotes, metadata, hashes and raw never change.
When changed, the attempt retains submitted-receipt.json and format-repair.diff;
receipt/candidate/suggestions contain the normalized version reviewed and
promoted. This consumes no extra attempt or semantic reviewer round. Ambiguous
formatting and any meaning change require the ordinary correction process.
