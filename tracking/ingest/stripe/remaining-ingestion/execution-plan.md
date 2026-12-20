# Stripe remaining ingestion execution plan

**Goal**  
Promote the approved S09 drafts and settle the exact 3,965 remaining captures through S10–S49.

**Approach**  
The approved manifest determines round order and raw identities. Each round uses the established triage, independent review, serial drafting, and wiki validation workflow. Accepted artifacts and exact hashes are retained in each campaign directory. The global progress ledger records verified round checkpoints.

**Approved scope**  
[Workflow](workflow.proposed.md) · [Manifest](manifest.proposed.json) · [Authorization](authorization.json)

## Execution checkpoints

- [x] S09 promotion. Reverify the proposal, source baselines and three audits. Independently verify staged shared merges and concept changes, apply concepts first, and reconcile both wiki validation and the Stripe source count.
- [x] S10 activation. Compare all 100 round pins with the approved manifest and live raw sources. Reconcile current overlaps and record exact activation and audit selections.
- [ ] Each active round. Run complete triage and independent initial review, verify the fixed audits and both answers per capture, and record the reviewed disposition.
- [ ] Each source-required group. Pin source audit samples, draft serially with a complete primary read and independent initial review, and verify staged destination changes. Independently audit grouped merges and concept changes before local promotion.
- [ ] Each round close. Verify local factual attachments, raw-reference routes, validation and the accepted artifacts. Record unresolved and failed units by exact identity and move to the next eligible round. Resume an interrupted round from the last verified checkpoint.
- [ ] Queue close. Reconcile the 3,965 identities to terminal local ingestion, raw-reference routing, or documented open exceptions. Commit and push await separate approval.

## Failure handling

- A changed raw hash or discovered exact attachment pauses the affected unit for evidence reconciliation.
- A fixed audit marked partial or failed expands to all appropriate units in that round before acceptance.
- A changed destination baseline requires a fresh reviewed merge. Preserve independent edits.
- A stopped or failed worker can resume the assigned capture or be replaced under the same review independence rules.
- Scope, counters, and local-promotion hashes must agree before advancing the round ledger.
