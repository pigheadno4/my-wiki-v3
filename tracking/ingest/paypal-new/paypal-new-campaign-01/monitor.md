# PayPal developer portal P01 operational record

The [local authorization](authorization.json) covers round three of the [shortlist](manifest.json), with 53 PayPal guides and both captures per guide. No new collection, publication or further round was included.

| UTC on December 27, 2026 | Milestone |
| --- | --- |
| 05:42:55.180 | Activated PayPal developer portal P01 |
| 05:46:21.249 | Froze 52 curated routes and one direct lookup |
| 05:47:46.697 | Reduced admission from ten to eight and drained excess calls |
| 05:54:41.592 | Accepted all 52 independent reviews |
| 05:55:11.413 | Passed three fixed audits without expansion |
| 05:55:17.365 | Began 12 grouped reviews, largest ready prompt first |
| 05:59:13.712 | Reconciled 19 reports from eight groups |
| 06:00:31.534 | Started dependent rechecks |
| 06:01:49.329 | 10 of 12 groups had current approvals |
| 06:02:42.329 | Started dependent rechecks |
| 06:03:40.340 | 12 of 12 groups had current approvals |
| 06:03:48.051 | Installed 68 wiki files |
| 06:03:54.654 | Completed the scoped and global wiki checks |
| 06:06:09.893 | Completed the full repository suite |
| 06:06:27.594 | Completed the fixed retrieval checks |
| 06:06:36.448 | Reconciled this checkpoint and the original B48 control |

## Routing and publication boundary

The [evidence ledger](evidence.json) preserves both the file and collection record for every guide. There was no prior curated owner of these exact portal URLs. Four related legacy sources kept their own raw files. The [topic clarification](topic-amendment.json) explicitly includes security for guide 50 and the [recheck](routing-recheck/50-reference-guidelines-info-security-guidelines/decision.json) approved that destination. Guide 29 remains a direct directory in the [PayPal index](../../../../wiki/paypal-index.md) with a [dated diff](direct-reference.diff). The existing PayPal company count was advanced from 179 to 231 by the 52 new curated sources. It was not recounted across other corpora.

## Admission and recovery

The [event log](events.jsonl) and [review schedule](merge-review/schedule.json) preserve prompt sizes, admission, release, decisions and provisional recording times. Reviewer and draft sessions used the same limit. The pool remained at eight after the first reduction. A local plugin marketplace update emitted diagnostics which the transport guard initially classified as unexpected actions. Five orders retried once each. The second transports for [Vault](merge-review/paypal-vault/0e91841aedff4e33/recovery.json) and [web SDK](merge-review/paypal-web-sdk/14d5e6574c815a46/recovery.json) completed successfully but repeated the startup warning. After the pool drained, the coordinator verified their order, session, response shape and completion. Only correction requests were recovered. Fresh independent reviewers approved the revised work. Later calls distinguished this startup diagnostic from agent actions.

The first reviews stayed immutable while fixes were prepared. The [reconciliation](merge-review/reconciliation.json) records the shared issue, individual reports and final owners. [Installation](promotion/installed.json) followed a second check of ownership, raw hashes, the affected review inputs and the original destinations. The [checkpoint verifier](verify.py) checks this installed state. Later approved edits will naturally change live hashes.
