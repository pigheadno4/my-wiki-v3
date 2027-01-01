# Query benchmark protocol

Use the [previous recheck](../2026-12-29-c71-c77-recheck/protocol.md) as the paired control and the [original scoring criteria](../2026-12-29-c71-c77/protocol.md). Reuse the same December 27 captures and their recorded predecessors. Reuse the earlier ingestion and catalog work. The saved original and recheck ledgers, comparison grades and answers are fixed. Do not collect sources, re-ingest, rerank the corpus for scoring, or retry answers. Measure new reader sessions only.

## Changes under test

- Require every decision-changing limitation in the actual answer. If evidence consists of examples, say how far they apply and what remains unknown. When notes duplicate a qualification, write the answer first. Only the answer earns credit.
- Keep the same 48 main IDs, eight readers and six questions per group. Replace the previous fixed groups with the [balanced schedule](schedule.json). The [six extra questions](extra-questions.json) stay together and run once when a slot opens. They are graded and timed separately. All readers receive [the same instructions](reader-instructions.md) and only their own [packet](packets/). No scores, answers, expected owners, routes or D6-specific hints go to readers.

## Scheduling and timing

The old ledger gives group durations, not per-question timings. For each ID count unique cited dated files and their total bytes. Only these counts and group durations go into the planner. Within each old group, distribute its elapsed seconds proportionally to `2 + file count + log2(1 + bytes / 65536)`. The constant allows for answering work, and the logarithm discounts unusually large files. These are scheduling heuristics. The previous citations are a proxy for reading effort and may omit uncited reads.

Assign the largest estimate to the lightest group with space, and start heavier groups first. Preserve IDs and wording when regrouping. Retain the [frozen plan and rule hashes](frozen.json). Compare reader windows from the first retrieval start to the last answer saved, start spread, slowest group, median group and summed reader seconds. Exclude coordinator grading and the extra set from the 48-question timing. Compare the nine-group outer interval separately to account for overlap. Groups have changed membership. No per-question speed is inferred.

## Grading

Keep the original first reader outputs. The coordinator checks each answer against the requested facets and dated citations. The strict grade requires accuracy, completeness and grounding. The separate citation check verifies raw identity, digest, date, line ranges and both dates when asked. A more specific valid authority may substitute for an expected owner. A missing decision caveat in the answer still fails completeness even when the notes supply it. A diagnostic about the search itself need not be part of the answer.

D6 must state the correct instrument identifier, applicable permissions, correction and verification effects and irreversible deletion. Look specifically for the difference between examples of verification issues and evidence of which field edits automatically affect verification. The expected uncertainty must be supported by the evidence and visible in the standalone answer. Grade the same way as the control. Preserve the result whether it passes or fails. Keep J1–J6 on the pre-existing [extra rubric](../2026-12-29-c71-c77-recheck/protocol.md).

The test compares entire workflows on a deliberately difficult sample. Both changes are applied together. One run per configuration and variable service load cannot isolate the effect of either change.
