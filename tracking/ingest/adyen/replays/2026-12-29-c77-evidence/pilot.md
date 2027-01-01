# Adyen evidence and consistency checks

Offline proposal for the December 29 C77 replay. These checks have no effect on the active ingestion rules, model calls, approval limits, campaign state or wiki. See the [results](report.md).

## 1. Verify the evidence actually sent

Before each draft, independent review, retry, replacement, audit or combined review, build the expected evidence list from the trusted scope. Bind the owner, exact operation or event, canonical URL, snapshot date, path and raw hash. For a revision require the earlier and current captures in order. For a new guide require one current capture. Resolve named related evidence to its own source and date. Carry an outstanding requirement through corrections until review disposes of it.

Inspect the final rendered message against that list. Check every complete numbered body, its locator and its digest, including repeated occurrences. A set of unique hashes loses the evidence needed to diagnose duplication. For selective shared reviews, verify the exact approved contributions, prior context, diff, complete pairs and excerpt digest the order requires. Preserve selective retrieval. A relevant example from another endpoint cannot supply a missing operation.

**Stop the affected dispatch** on a missing, substituted, duplicated, reversed, mislabeled or altered required capture. Rebuild and recheck the packet without changing the draft or dropping the failed order. Never transfer an earlier approval to another version. If a new review or correction needs authorization under the active rules, keep that requirement. Independent work can continue within the shared limit.

Historical claims have three distinct sources of evidence. The raw snapshot documents what the provider said. The old wiki passage documents how the wiki summarized it. A placement record documents when a caption appeared. Match each assertion to the relevant source. A precise passage tied to the frozen page is sufficient when it includes the governing qualification. Supply the original caption and dated placement evidence when the text makes that claim. For a missing passage, ask the reviewer to verify or narrow the historical assertion. Never infer the placement date from the ingestion date of another file.

The [evidence checker](evidence.py) models the two supplemental contracts that existed in C77. Their activation comes from the earlier reopening and known dependency, independently of the packet received. A live implementation should save the expected dependency list in the trusted order before rendering, with a reason for any later change. The C77 fingerprints are replay evidence only.

## 2. Compare relevant claims earlier

Build a dated index once from the frozen inputs and old chapters. Limit comparisons to linked operations, named method guides and product variants sharing the issue. Use the earlier and current versions of the exact operation for any change claim. Cross-references can reveal a conflict without changing the primary operation's contract.

After each draft, compare the overview, details, change, reciprocal caption and both standalone answers. Check the rendered warning against the change. A qualification in another field does not resolve a standalone claim. Ask a single independent reviewer to check the affected fields with the supporting locators. Related source drafts can finish in any order. Use only the currently approved version for comparisons between contributors. Repeat the comparison when the other side arrives.

Before combined review, compare the actual proposed additions, earlier prose, linked captions and source receipts. Check whether a statement naming a subset of variants omits another affected variant. Verify that correction of a historical claim identifies the right operation and that the required excerpt was supplied. Revoking a source invalidates dependent comparisons and contributions. Every combined decision must bind the current receipts.

**Keep semantic prompts advisory.** Show the reviewer the specific field, issue and dated passages. Group repeated prompts for the same claim, keeping pointers to each affected field. Do not automatically change a claim, reject a guide, count a second appearance as a second defect, suppress reviewer findings or skip combined review. Resolve a prompt against the eventual correction or the supplied evidence. The pilot does not estimate the human or model cost of reading prompts.

## What to measure on an unseen batch

Keep the shared limit at ten, with fallback to eight. Freeze the checks before the first dispatch. Log evidence failures, time to rebuild, prompts accepted or dismissed by reviewers, return reasons, reopened sources and final approval times separately. Track elapsed time, intervals with no active jobs, local check cost and the delay from a review finishing to its approval being recorded. Preserve every attempt, answer and failed order. Report any changes to review quality separately from elapsed time.
