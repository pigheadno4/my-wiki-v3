# Consistency review and verification

[Results](report.md) · [Original findings](../2026-12-29-c71-c77/screening.md) · [Repair evidence](repairs/) · [Independent reviews](reviews/)

## What was checked

The selected population is fixed at C71–C77. The selected sources cover 468 guide revisions, 109 API revisions and 54 new guides. Four linked September owners have new cross-references or warnings. No December file was substituted into their existing raw lists. The captures for [CashOut and split exceptions](linked-evidence.json) are independently verified inputs to the relevant reviews.

The [decision replay](decision-checks.csv) compares both versions under the new checks. It includes the original 2169 catalog caption, both affected POS summaries, the pilot capture order, the two parallel CashOut routes and the partial-capture family. The 16 affected owners raised prompts on the earlier wording. No prompt remained for those current claims. The unchanged PayBright page and settings comparison pages did not trigger. This tests known failure patterns. It cannot measure recall across every possible error.

The [general screen](claim-screen.json) returned 36 field matches, down from 57. Of those, 18 concern historical text, 9 concern answer text and 9 concern a current overview, chapter or dated change. Repeated prompts and changes in the checks make a defect rate inappropriate.

| Scope | Disposition |
| --- | --- |
| Partial captures | All 11 remaining initial-capture prompts refer to preserved history. Five overlapping historical installment prompts distinguish refunding an installment from cancelling an uncaptured payment. The current [12-guide check](partial-captures.csv) passes. |
| 31, 206, 2192 | Credential and interface roles remain separate. A read role alone establishes no write permission. |
| 86 | [The revised text](repairs/86.json) distinguishes a wire cutoff from recipient eligibility in the CZK tables. |
| 137, 142, 145 | Promotion, offer request, acceptance and reporting are distinct. [145](repairs/145.json) now identifies the UI instruction and what acceptance acknowledges. The comparison in 142 concerns preserved reporting text. Keep advance disclosures and jurisdiction-specific instructions in context. |
| 487, 504, 506 | [487](repairs/487.json) separates the component URL from the product literal. [504](repairs/504.json) distinguishes API checks, prioritized routes, permitted retries and bank-detail recovery. [506](repairs/506.json) distinguishes all valid routes at configuration from the first valid route for the amount at execution. Current answers retain the relevant scopes even when the detector misses alternate wording. |
| 646, 759 | The captures require the caller to supply translated text where a translation is needed. Archived answers abbreviate that condition. No language support change was established. |
| 1967 | [The revised chapter](repairs/1967.json) flags the required split account missing from the Commission example and separates top-level and split currency instructions. |
| 2608, 2611 | The summaries separate maximum length and Visa clearing truncation. Use the original field rows for exact passenger formatting. |

The [three additional prompts](advisories.json) concern two topics. The [3151 placement record](../../adyen-campaign-77/supplements/webhook-date.txt) distinguishes the September capture from the October insertion. In the split topic, the profile selection paragraph addresses automatic rules and the Customer Area caption describes edits to a profile. Neither promises carryover of explicit authorization splits for a changed amount. The [pilot paragraph](../../../../../wiki/concepts/adyen-automatic-split-configuration.md#L43) now addresses that branch directly.

The [29 numeric matches](numeric-screen.csv) are unchanged from the control. This scan can flag formatted amounts, dates and numbers from linked documents. No new unexplained quantity was identified. The [topic check](topics.csv) again sees 92 of 183 repeated tags without a matching tagged concept. All explicit routes work. No one-page-per-tag expansion was attempted. The separate review items 1054 and 1059 remain outside scope.

## Verification

[Review integrity](validate_repairs.py) checks the original artifact hashes, reverses each recorded edit and regenerates its exact diff, checks the quote locations, reconstructs the independent orders and confirms an approved result for each factual replacement. Only the replacement answers in the reviewed records overlay the controls for screening. Older campaign verifiers expect the pre-audit bytes. Use the recheck script below to verify the historical approvals and live replacements together.

The [fresh timing snapshot](timed-snapshot/) precedes the two follow-up edits. The [clean repeat](comparison.json) verifies both the ranking comparison with that snapshot and repeatability of all result ledgers. Machine-specific timings and unrelated inventories can vary. The temporary question packets mentioned in [reader instructions](reader-instructions.md) contained just the six IDs and question texts for the assigned letter. Saved answers remain unchanged.

[Focused tests](test-results.json) passed for all 89 Adyen and 11 catalog cases. The full 1,090-test suite reported six GitHub registry failures. Running those registry tests alone reproduced the same six, covering packet sizes, version tracks and collection cadence. [GitHub inventory](validator-github-after.txt) passed on repeat after an [initial mismatch](validator-github.txt). The [global wiki check](validator-after.txt) still shows the same 11 PayPal findings as [before](validator-before.txt). No changes were made to those collections or rules.

Run from the repository root with an empty output folder to recompute the offline checks and verify the frozen first answers. These commands do not contact any model or modify wiki pages.

```sh
audit=tracking/ingest/adyen/audits/2026-12-29-c71-c77-recheck
out=$(mktemp -d)
python3 -B "$audit/audit.py" "$out"
python3 -B "$audit/replay_checks.py" "$out"
python3 -B "$audit/verify_answers.py" "$out"
python3 -B "$audit/compare.py" "$out"
```
