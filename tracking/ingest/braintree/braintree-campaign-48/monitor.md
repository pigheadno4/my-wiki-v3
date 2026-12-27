# Braintree B48 operational record

Completed in the local wiki on December 27, 2026. The [scope](authorization.json) covers the 84 new or recovered Braintree pages in [round two](manifest.json). See the [dispatch rules](dispatch-contract.md), [campaign state](campaign.json), [events](events.jsonl) and [comparison with B47](retrospective.md).

| UTC | Event |
| --- | --- |
| 03:21:53.976 | Activated the local B48 campaign |
| 03:25:33.407 | Froze 80 source and four reference decisions |
| 03:35:46.560 | Lowered the shared ceiling from ten to eight |
| 03:39:06.027 | All 80 source receipts approved |
| 03:39:45.812 | Three fixed source audits passed |
| 03:39:51.585 | Started full review of the 14 assembled groups |
| 03:41:39.817 | Four groups requested changes |
| 03:44:13.046 | Reviewed four changed groups and one affected partner |
| 03:45:03.742 | All 14 groups approved |
| 03:45:39.758 | Installed all 98 wiki files |
| 03:45:46.101 | Completed scoped and global wiki validation |
| 03:48:40.260 | Completed 168 assisted questions |
| 03:51:21.481 | Finished the full test suite |
| 03:51:28.445 | Closed after reconciling B47, B48 and the wiki |

## Review and installation

The [routing register](routes.json) accounts for every capture, including four direct references. The [source queue](jobs.json) has no open, held or in-flight entries. All [fixed audits](source-audit.json) passed without expansion. The [initial review](merge-review/initial.json) and [final review](merge-review/summary.json) retain both decisions for each resubmitted group. The [correction record](promotion/corrections.json) includes the provisional cross-page warnings, later findings and the three caption changes. The first review used [167 distinct supporting files](support.json). The corrected orders [also supplied pinned mobile Drop-in records](merge-review/extra.json) to the 3DS and PayPal reviewers. The updated query orders include related captures for the cross-guide findings.

The shared ceiling reached 10 before fallback and 8 afterward. Launcher diagnostics on jobs 79 and 77 concerned local marketplace updates. Both were rejected and retried with identical prompt hashes. Neither changed the source attempt count. See [call accounting](verification.json) for the complete totals.

The first installation check found another session's PayPal SDK entry in the root log. It stopped before writing. The coordinator rebuilt only the changed log contribution against its latest baseline. Compare the [precheck plan](promotion/plan-before-log-update.json) to the [installed plan](promotion/plan.json). The other 97 file pairs match exactly. The [installation record](promotion/installed.json) lists concepts, then sources, then catalogs and logs. The 860 website entries appear once each in both catalogs. The 17 GitHub entries bring the total to 877. The four direct references have no source file or draft.

The [validator](verify.py) reconciles the installed checkpoint, receipts, independent decisions, ledger, quotations, catalog routes, query results, scheduler and [before/after checks](validation.json). The [control fingerprint](control.json) covers all 967 files under B47. Run the validator against this checkpoint before further changes to shared pages. The [timing script](metrics.py) reads the saved events independently of later wiki updates.
