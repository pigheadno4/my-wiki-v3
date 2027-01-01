---
title: "Braintree Collection and Ingest Log"
type: log
tags: [braintree, github-repository, operations]
---

> Braintree-specific collection and ingest history. The root [[log]] keeps a concise cross-provider chronology.

## [2027-01-01] ingest | braintree-web@4.0.0-alpha.0 (pinned prerelease)

Full additive ingest `github-99e800280a0c7b5ed538` at `9672fcf9dcd6100b74ca863e8691bb7bfc019dc6` with approved focused reading. Included the one-time `MIGRATION.md` supplement, reviewed payment and migration paths against stable v3, and checked file sizes, hashes and Git blob IDs for the 251-file preview, 333-file stable snapshot and guide. [[source-github-braintree-web]] and [[changelog-github-braintree-web]] distinguish Promise migration, PayPal v5 intent and v6 vaulting, missing return helpers, Venmo usage, wallet readiness and 3DS2. Updated five concepts and the Braintree catalog. Preserved all v3 history, `3.148.0` as the weekly stable baseline and the existing source count. No production or live payment test.

## [2026-12-28] ingest | Android Drop-in `default-branch@279ec67`

Focused delta `github-722e18984d3a7d49d760` from `55fc0bd`, after iOS. Reviewed both READMEs with credential values hidden, the comparison and cumulative source and changelog. Verified 330 file sizes, SHA-256 hashes and Git blob IDs. Only the README changed. The v6 table and notice now match the website: deprecated October 1, 2026 and unsupported October 1, 2027. Updated [[braintree-android-sdk]], [[source-github-braintree-android-drop-in]], [[changelog-github-braintree-android-drop-in]], five guide notes and the catalog. Preserved the July and September notices as history, the certificate guidance, the October tooling qualification and `drop-in@6.17.0`. No new release, source page or payment code change.

## [2026-12-28] ingest | iOS Drop-in `default-branch@42749c1`

Focused delta `github-8671e5eef7e460f90048` from `ae66bc6`. Read both READMEs, the comparison and cumulative source and changelog. Verified 406 file sizes, SHA-256 hashes and Git blob IDs; only the README changed. The v9 notice and table now agree with four website guides on October 1, 2026 deprecation and October 1, 2027 unsupported status. Marked the earlier July and September dates historical and retained the stale Feedback warning. Updated [[braintree-ios-sdk]], [[source-github-braintree-ios-drop-in]], [[changelog-github-braintree-ios-drop-in]], those four guide notes, the older Apple Pay notice and catalog. No new release, source page or payment code change.

## [2026-12-28] ingest | Braintree GraphQL `default-branch@eb3aaef`

Focused delta `github-81066c711a7e49f384cb` from `9f76e60` to `eb3aaef`. Reviewed all changed schema definitions, their prior versions, the comparison, three new changelog entries and cumulative wiki history. Verified all six snapshot files by hash and the unchanged changelog history byte-for-byte. Recorded Mastercard external-vault inputs, risk score factors and Account Updater status in [[source-github-graphql-api]] and [[changelog-github-graphql-api]]. Updated [[braintree-payment-platform]], [[braintree-fraud-protection-advanced]] and [[braintree-account-updater]]. The August and October snapshots remain available. This update did not add a new source page.

## [2026-12-27] ingest | Braintree website B48

Reviewed 84 new and recovered December 26 website captures. Added 80 independently reviewed sources and four direct raw references in [[braintree-index]]. The 860 website sources and 17 GitHub sources total 877. New topics include [[braintree-fxaas]] and [[braintree-card-brand-monitoring]]. The round also covers [[braintree-3d-secure]], [[paypal-braintree-integration]], web and mobile SDK variants and In-Person reader management.

## [2026-12-27] ingest | Braintree website B47

Reviewed 45 revised Braintree website guides and references from December 26 against the September 16 captures. Updated 45 existing source pages and clarified two related historical entries. The 780 website sources and 17 GitHub sources still total 797. The refresh covers [[braintree-3d-secure]], [[braintree-auth]], [[braintree-forward-api]], [[braintree-payment-methods]] and mobile checkout. See [[braintree-index]].

## [2026-12-27] ingest | Braintree iOS `braintree-ios@7.14.0`

Focused full additive ingest `github-fa60729e483fd9ee1440` from 7.13.1 (`ce6eb66`) to 7.14.0 (`5833ee8`). Verified both snapshots (292 and 293 files) and unchanged changelog history. Reviewed two added, 74 modified and one removed path plus affected prior code; 217 files were unchanged. Recorded the SwiftUI Pay Later button and color enum, request mutation, tokenization, CocoaPods cutoff and README conflicts in [[source-github-braintree-ios]], [[changelog-github-braintree-ios]] and [[braintree-ios-sdk]]. Updated company and index; 797 sources retained. No cross-company comparison, binary inspection, build or payment execution.

## [2026-12-27] ingest | Braintree iOS `braintree-ios@7.13.1`

Focused delta `github-674c6ae8bd92565a15bb` from 7.13.0 (`020dfb7`) to 7.13.1 (`ce6eb66`). Verified both 292-file snapshots by hash and checked unchanged changelog history. Reviewed four changed files and affected prior code; 288 files were unchanged. Recorded the GraphQL header correction, card BIN and Venmo response formats and missing-field behavior in [[source-github-braintree-ios]], [[changelog-github-braintree-ios]] and [[braintree-ios-sdk]]. Preserved the separate `9cfa623` record. Updated company and index; 797 sources retained. No cross-company comparison, SDK build or payment execution.

## [2026-12-26] ingest | Braintree Android `braintree-android@5.35.0`

Focused delta `github-7014b5776bf67b659fcf` from 5.34.0 (`19dfe57`) to 5.35.0 (`66a1d74`). Verified the 398-file and 408-file snapshots by hash and checked unchanged changelog history. Reviewed changed files and affected prior code: 10 added, 14 modified, 384 unchanged. Recorded PayPal and Venmo recovery, Pay Later request mutation, tokenization timing, XML example mismatches and unchanged vaulting requirements in [[source-github-braintree-android]], [[changelog-github-braintree-android]] and [[braintree-android-sdk]]. Updated company and index; 797 sources retained. Tests and demo were outside the snapshot. No cross-company comparison or Android execution.

## [2026-12-26] ingest | Braintree Android `braintree-android@5.34.0`

Focused delta `github-2e5e9c24262949aa5835` from 5.33.0 (`04b82bb`) to 5.34.0 (`19dfe57`). Verified both 398-file snapshots and unchanged changelog history. Nine retained files changed. Recorded Google Pay and 3DS launcher keys, the registration timing conflict, Google Pay attempt ID and SEPA registry constructor in [[source-github-braintree-android]], [[changelog-github-braintree-android]] and [[braintree-android-sdk]]. Updated company and index; 797 sources retained. No PayPal or Venmo implementation change, cross-company comparison or Android execution.

## [2026-12-26] ingest | Braintree PHP `braintree_php@6.40.1`

Focused delta `github-55fad8270260485344fa` from `6.40.0` (`b116668`) to `6.40.1` (`5b201c4`). PHP restores integer path IDs and retains them in dispute messages. Compared customer, payment-method and transaction ID checks across PHP, Node.js and Ruby in [[braintree-server-sdk]]. The PHP zero-value restrictions remain method-specific. Verified 452 PHP file identities and the unchanged changelog history. Four retained files changed; two upstream tests were outside the collection policy. Node and Ruby helper checks ran offline. PHP was reviewed from source, with no gateway calls. Updated [[source-github-braintree-php]], [[changelog-github-braintree-php]], company and index; 797 sources retained.

## [2026-12-26] ingest | Braintree Node `braintree@3.41.1`

Focused delta `github-670c31d3a921e8a97360` from `3.41.0` (`5d24276`) to `3.41.1` (`5a28ddb`). Safe integer IDs pass the shared path check again. The change affects customer, vaulted-token and transaction paths, not vault creation, sale or reversal rules. All 23 upstream changes accounted for, three retained files changed and 167 unchanged. Verified both snapshot inventories and ran nine offline helper checks per version. No live gateway calls. Updated [[braintree-server-sdk]], [[source-github-braintree-node]], [[changelog-github-braintree-node]], company and index. Earlier history and 797 sources retained.

## [2026-11-30] ingest | Braintree Mobile SDK Tooling `42661bf`

Delta from `a3b0ffe` with approved focused reading. The Slack digest switches to three review stages sorted oldest first; the stale-activity threshold and inner-source weekday restriction are removed. The README, workflow schedule, and August baseline remain unchanged. No workflow was executed. See [[source-github-mobile-sdk-tooling]] and [[changelog-github-mobile-sdk-tooling]].

## [2026-11-07] ingest | credit-card-type@10.3.1

- Approved delta `github-84021be2188f8cfe1577`, SHA `b1ca7027bcba9377382abaf7db8d6902c8842ec1`, claimed only after the notes revision completed. Fully read all eleven assigned paths and affected matching context. Two modified/twelve unchanged files; all 28 sizes/SHA-256/Git blob IDs and evidence hashes verified, four upstream changes classified. Adds Elo ranges `650057-650081` and `651680-651704`, no API/algorithm/dependency change. Concepts first, then cumulative source/changelog/company/catalog/logs; source_count and all history preserved. No upstream suite/build/install/browser/payment execution, commit or push. [[source-github-credit-card-type]] [[changelog-github-credit-card-type]]

## [2026-11-07] ingest | credit-card-type@10.3.0 notes revision

- Approved delta `github-33914676c405b863373a`, same SHA `fbd8ed80a411fa9b238055208c19a7323cd38e21`, all 14 retained files unchanged. Fully read all five assigned paths; records newly available upstream Troy note and distinguishes June commit-backed date, October publication, August baseline and today's evidence ingest. Original raw/knowledge preserved; concept first, then cumulative source/changelog/company/catalog/logs. Source_count unchanged. No upstream tests/build/payment execution, commit or push. [[source-github-credit-card-type]] [[changelog-github-credit-card-type]]

## [2026-11-06] ingest | braintree-web@3.148.0

- Approved focused-reading delta, work item `github-b0a5af655a25673da0cb`, SHA `0b989560481a1274a8fda27e426f6297d3bde552`, after 3.147.0. Twenty modified/313 unchanged files; all 666 prior/current sizes, SHA-256 and Git blob IDs verified. Packet/release/comparison hashes match; old raw changelog tail identical. Notes label November 2, GitHub publication November 4, collection November 5; ingestion November 6.
- Records v6 frame cleanup, conditional shared/load-order-sensitive `shopperSessionId` forwarding, exact Instant Verification fingerprint-shim removal and `credit-card-type` 10.2.0 -> 10.3.1. Two existing concepts updated before source/changelog/company/catalog/logs; all earlier knowledge and source_count 797 preserved. Helper-only checks are not hosted execution. No new comparison, supplement, upstream suite/build/browser/payment execution, commit or push. [[source-github-braintree-web]] [[changelog-github-braintree-web]]

## [2026-10-30] ingest | iOS `default-branch@9cfa623`

- User-approved full ingest with focused reading, work item `github-5efc2eb4eec2312c8b58`, exact SHA `9cfa6232f165285ee7cfbdb644329c7e7a97c180` after released 7.13.0. Two selected changed/290 unchanged files; all 584 snapshot file sizes/SHA-256/Git IDs and packet/comparison hashes verified. Old raw changelog tail is identical. The selected comparison is not an exhaustive upstream-repository diff.
- Records the GraphQL version header correction, upstream-announced uppercase BIN/two-letter country formats, and unchanged `"Unknown"` fallback/pass-through caveat. Concept updated first, then cumulative source/changelog/company/catalog/logs. All 7.13.0 and earlier history and source_count 797 preserved; package identity remains 7.13.0. No SDK build, gateway/payment execution, commit or push. [[source-github-braintree-ios]] [[changelog-github-braintree-ios]]
- Fixed the narrow full-mode reading-expansion crash for ref packets on release-tracked repositories, with a failing-then-passing regression test; immutable packet unchanged.

## [2026-10-30] ingest | Node `3.41.0`

- Approved focused-reading delta `github-bc23622312cd10e17c98`, exact SHA `5d24276b0a8345735c657c45af13b93af40e945d`, from 3.40.0. Five changed/165 unchanged retained files, 11 upstream dispositions and no gaps/unclassified changes. All 340 file sizes/SHA-256/Git IDs verified; old changelog tail identical.
- Records reversal with existing path checks and unfiltered options forwarding, resolved validation-result versus rejection handling, previous Mastercard external-vault signature additions and five constants. No dependency/runtime changes. Concept first, then source/changelog/company/catalog/logs; all 3.39.0/3.40.0 history and source_count 797 preserved. No Node/npm install, upstream tests, gateway/payment execution, commit or push. [[source-github-braintree-node]] [[changelog-github-braintree-node]]

## [2026-10-29] ingest | PHP `6.40.0`

- Approved focused-reading delta `github-84f7911300e61e51e4b1`, exact SHA `b116668cb1c66b10aceb71e7753a49fbf4e44fd6`, after completed 6.39.0. Six changed/220 unchanged retained files, 33 upstream dispositions, no gaps/unclassified changes; 452 snapshot identities and unchanged historical changelog tail verified.
- Records dynamic-property deprecation fixes, unchanged signing/payment logic, comment-only ACH mandate change, and separate minimum/tested/recommended PHP runtime guidance. Upstream security advisory attributed, not independently validated or fixed by SDK installation. Existing concept first, then source/changelog/company/catalog/logs; all earlier knowledge and source_count 797 preserved. No PHP/runtime/payment execution, commit or push. [[source-github-braintree-php]] [[changelog-github-braintree-php]]

## [2026-10-29] ingest | PHP `6.39.0`

- Approved focused-reading delta `github-298027a645fc102ea083`, exact SHA `883a2199aad6f3e1e4796d0f3bea6725c981fd85`, from 6.38.0. Six changed/220 unchanged retained files; no gaps/unclassified changes; 452 snapshot identities verified and older changelog tail identical.
- Records reversal, NoValidate's retained checks and exception semantics, previous Mastercard external-vault inputs and five validation constants. Existing concept first, then cumulative source/changelog/company/catalog/logs; all older history and source_count 797 preserved. No PHP/gateway/payment execution, commit or push. [[source-github-braintree-php]] [[changelog-github-braintree-php]]

## [2026-10-29] ingest | Ruby `4.42.0`

- Approved delta with focused reading, serially after completed 4.41.0. Exact SHA `647f4bb8a45a869cb4d664077d28287881d299b1`; seven changed/194 unchanged retained files, no gaps or unclassified changes.
- Adds reversal with gateway-selected void/full refund, external-vault Mastercard link inputs and six error constants, with partial-refund/signature/eligibility limits. Concept first; cumulative source/changelog/company/index/logs updated; all 4.40.0/4.41.0 history and source_count 797 preserved. No Ruby/gateway/payment execution, commit or push. [[source-github-braintree-ruby]] [[changelog-github-braintree-ruby]]

## [2026-10-29] ingest | Ruby `4.41.0`

- Approved full additive override github-be3efdba5e2af9ed5f3d, SHA f3d70148cb0a68e8a20160b9a8e4e01e7d79d1df, with focused reading of21 modified retained files, affected prior comparison context, Util dependency and cumulative wiki history; unchanged source/manifests/history mechanically verified. Both201-file capsules pass402 size/SHA-256/Git identities; full assignment210,46 upstream dispositions, no gaps. Raw changelog retains1308 prior lines,6 inserted.
- Records preferred-token remapping/caller preservation,15-gateway path checks and Ruby-specific exceptions/stringification, ACH search/refund signature and non-encoding query forwarding. Existing concept first; cumulative source/changelog/company/catalog/logs updated, all4.40.0 history and source_count797 preserved. No Ruby/gem/gateway/payment execution, cross-company comparison, extra collection, commit or push. Details [[source-github-braintree-ruby]] and [[changelog-github-braintree-ruby]].

## [2026-10-29] ingest | Android Drop-in `default-branch@55fc0bd`

- Approved serial delta `github-dfc8b50ca037e584c6cc`: `72c05861a0e903e19bc9baca8bc0740b0b1ed57c` -> `55fc0bd3a43299af800a5d94a71f8c9853069818` (upstream October 20). Focused reading: both changed root/library Gradle files and prior versions, comparison and full cumulative source/changelog; manifests/unchanged evidence checked mechanically and relevant shared sections read. All 330 file sizes/SHA-256/Git blob IDs pass; two changed/163 unchanged, two upstream dispositions, no exclusions/gaps/unclassified changes.
- Records Dokka 1.9.20, doc-tool jsoup/freemarker declarations, removal of two old publishing classpath entries and test-only JUnit 4.13.2. Native payment code/API/pins/floors remain unchanged; 6.17.1-SNAPSHOT is not a stable release. Post-deprecation tooling maintenance versus unchanged no-updates notice qualified in source/concept, not treated as renewed support. Existing concept first, then source/changelog/company/index/logs; all 6.17.0 and 72c0586 history and source_count 797 preserved. No Android build, dependency resolution, docs/device/payment execution, extra collection, commit or push. Details [[source-github-braintree-android-drop-in]] and [[changelog-github-braintree-android-drop-in]].

## [2026-10-27] ingest | iOS Drop-in `default-branch@ae66bc6`

- Approved serial delta `github-fce4c89c9e41ed166c99`: `d951d104ac960188824bda191be2f57c57351a31` -> `ae66bc646250711940d72834caab3c377d485879` (commit 2026-04-23). User approved focused reading: complete old/new README, comparisons and cumulative source/changelog; mechanically verified manifests/unchanged evidence and relevant shared company/index/log sections read.
- Only README changed among 203 retained files; all 406 prior/current size/SHA-256/Git blob identities pass. September 2026 deprecation/no-update and September 2027 unsupported notices, suspension qualification and modular migration direction ingested; original 9.14.0 implementation/dependencies/history preserved. v8 April 2023 unsupported date is retrospective.
- Recorded stale Inactive/active-development wording and the retained website guide's October dates with reciprocal source warnings. Neither source proves present policy or automatic payment suspension. Existing iOS concept updated first, then source/changelog, company/catalog/logs; source_count 797 unchanged. No cross-provider comparison, new collection, SDK/payment execution, commit or push.

## [2026-10-23] ingest | GraphQL `default-branch@9f76e60`

- Approved additive full override for `github-95315bcbe1395348621a`: `3a89f427466a0a978dbfcfd953913f4e76c3264a` -> `9f76e60580da00f6740a20692d0b5ea2f313d93e`. Explicit focused reading of changed definitions/affected prior definitions, notes and cumulative history; unchanged schema/history/generated evidence mechanically verified, shared wiki sections read. Source/changelog retain all earlier body lines.
- Ingested PayPal shipping-input removal/replacement, merchant-account filter name/type change, nullable subscription output but still-required create input, 3DS stable-device ID and Smart Authentication status, US e-commerce card refund-surcharge attribution, customer names and OAuth-scope documentation. Formal deprecation flags versus old warning prose, dated annotations versus rollout, existing returning-buyer methods and SDK/eligibility boundaries remain explicit.
- Three-file capsule / 615,078 bytes; two modified, README unchanged. All six current/prior raw file sizes/SHA-256/Git blob IDs verified; temporary patch replay reconstructs the current snapshot byte-for-byte and the old raw changelog remains an exact suffix (48 new lines). Three existing concepts updated first, then source/changelog/company/index; source count unchanged, no new cross-provider comparison. No API/payment execution, commit or push.
- Close checks: seven typed pages pass, links on all nine touched pages resolve, original source/changelog body lines preserved in order, index entries unique and source_count unchanged. Both GraphQL packets pass GitHub validation; ten pre-existing errors in five unrelated repositories remain, zero pending items. Successful retry recorded by the existing index generator; stale budget failure cleared. Review: `tracking/github/repos/braintree/graphql-api/ingest-review-9f76e60-2026-10-23.md`.

## [2026-10-20] ingest | Android Drop-in `default-branch@72c0586`

- Approved serial delta `github-8540369a45f6df31a495`: `da8a702bb37e3a4567e5ba4dd8cbc2257acc37c7` -> `72c05861a0e903e19bc9baca8bc0740b0b1ed57c` (upstream 2026-04-23). Explicit focused-reading exception: three assigned changed documents and affected prior files, complete source/changelog and comparison read; manifests mechanically verified and relevant shared-page sections read. Credential values omitted from display, never changed in raw. Both 165-file snapshots hash/size verified.
- Ingested README deprecation/unsupported dates, modular migration recommendation, corrected certificate warning and 6.17.1-SNAPSHOT/version-code metadata. Preserved 6.17.0 release history, 4.50.0 module pin and payment implementation. Flagged old Active/TBA and invalid date versus later notices, plus stale Inactive wording as of ingest.
- Reconciled two actual upstream changed paths with three stored-content changes: unchanged upstream migration-guide blob differs locally due to historical redaction/newline. No inferred credential rotation or new migration API. Updated existing Android concept first, then cumulative source/changelog, company and index; source count unchanged, no cross-company comparison needed. No SDK build, dependency resolution, payment execution, commit or push. Details [[source-github-braintree-android-drop-in]] and [[changelog-github-braintree-android-drop-in]].

## [2026-10-19] ingest | braintree-web@3.147.0

- Approved additive full ingest with focused reading, exact SHA `f3357c49c7b71f079d031c3ddf89cdfe444f6511`, released 2026-10-12. Fully reviewed changed implementation/content and affected prior/dependency code; unchanged source sections, cumulative changelog history and generated inventories checked mechanically. Verified all 666 prior/current file hashes and sizes: eight modified, 325 unchanged retained files per snapshot.
- Added v6 awaited return detection/resume for payment and billing-agreement wrappers, cached-failure recovery limits, shared locale normalization/update behavior, and Hosted Fields BIN-length validation. Flagged the locale comment/runtime contradiction: requested locale is cached before initialization succeeds. No new returning-buyer or saved-payment-edit introduction is inferred.
- Updated two existing concepts before the cumulative source/changelog, then company, provider index and logs. All older history and source counts preserved; no new comparison needed. No upstream tests, browser/payment execution, commit or push. Details [[source-github-braintree-web]] and [[changelog-github-braintree-web]].

## [2026-10-11] ingest | braintree_php@6.37.0 to 6.38.0

- Approved serial delta `github-6714266673554498ace5`, exact SHA `2a97c3d516a1ee66e710db8140a835d79789627a`; released 2026-09-16, collected 2026-10-10. User-approved focused reading: all changed implementation, affected prior code and helper/search dependencies; inventories and unchanged changelog history checked mechanically. Both snapshots verified: 452 file hashes/sizes, 19 changed and 207 unchanged retained files. Tests/fixtures intentionally excluded; empty upstream release-note body.
- Extended the existing path-ID helper across 14 gateway classes; method-specific local exception behavior and numeric-string/`empty()` boundaries retained. Added settlement shipping inherited by partial settlement, ACH-type search/constants, refund surcharge signature and validation code `97605`. No gateway acceptance, merchant enablement or payment-outcome proof.
- Existing concept audited and updated before cumulative source/changelog. Preserved the `6.37.0` baseline and old raw links; updated company, provider index and logs without adding source pages or changing source count. No cross-company comparison needed; version additions do not contradict baseline-qualified knowledge. No live PHP/gateway execution, commit or push.

## [2026-10-08] ingest | Braintree website C46

- Forty-five pinned English website raws fully read and independently reviewed through ten shared rolling child slots. Forty-five retrieval sources and seven existing reciprocal concepts, no new concept. Catalog797=780website+17GitHub; raw unchanged.
- First review44/45; forty-five full first reviews and one bounded targeted correction review, no repeated full review or terminal rejection. The correction removes an unsupported JavaScript-v3-only implication from a Payment Request raw locator while preserving its iOS-route/body mismatch. No coordinator semantic source amendment or canonical promotion repair.
- Fixed queries90/90PASS across twelve disjoint groups, overlapping ingestion; no query-source correction. Company/provider catalogs and counts aggregated once. Evidence and timing: `tracking/ingest/braintree/braintree-campaign-46/`.
- Collected website inventory785raws:784referenced; only the separately deferred27,225-word validation-errors/all/node page remains unreferenced. No collection, GitHub ingestion, code/rule/schema change, new framework, full unit suite, worktree, commit, push or next-campaign execution.

## [2026-10-07] ingest | Braintree website C45

- Fifty pinned English website raws fully read and independently reviewed through ten shared rolling child slots; overview/migration/deprecated pages dispatched early. Fifty retrieval sources and ten existing reciprocal concepts, no new concept. Catalog752=735website+17GitHub; raw unchanged.
- Initial review43/50; fifty full first reviews and seven targeted correction reviews, no repeated full review or terminal rejection. Corrections preserve Function versus deployment sharing, generic Client API routing, product-specific webhook retries, ordinary checklist steps, unresolved currency semantics, Node website versus exact-package syntax, and landing-page versus unread-link provenance.
- One supplemental-quote handoff was mechanically corrected before acceptance without changing source content. One coordinator stale-artifact submission failed closed and was recovered through the existing retry operation without another semantic analysis; original correct candidate and failure evidence retained. No coordinator semantic source amendment or canonical promotion repair.
- Fixed queries100/100PASS in thirteen disjoint groups; one audit-report object attribution corrected without source changes. Shared company/provider catalogs and counts aggregated once. Closure and timing evidence: `tracking/ingest/braintree/braintree-campaign-45/`.
- No collection, GitHub ingestion, code/rule/schema change, new framework, full unit suite, worktree, commit, push or next-campaign execution.

## [2026-10-07] ingest | Braintree website C44

- Fifty English website raws fully read and independently reviewed through ten shared rolling child slots. Fifty retrieval sources and thirteen existing reciprocal concepts; no new concept. Catalog702=685website+17GitHub. Raw unchanged.
- Initial accepted review47/50; fifty full initial reviews and three targeted correction reviews, no repeated full review or terminal rejection. Corrections preserve Channel API versus generic webhook contracts, merchant responsibility versus ownership, and optional report grouping plus central reporting discoverability. A raw Swift syntax observation was independently reconsidered nonblocking without a worker retry; original evidence retained.
- One coordinator mechanical promotion repair restored a historical reciprocal line split by a partial anchor and installed the exact approved new entry separately; no semantic source amendment. Shared catalogs/counts/logs aggregated once. Fixed queries100/100PASS;65-file typed validation and structural close passed. Runtime56m06s. Evidence: `tracking/ingest/braintree/braintree-campaign-44/`.
- No collection, GitHub ingestion, code/rule/schema change, full unit suite, worktree, commit, push or next-campaign execution.

## [2026-10-07] ingest | Braintree website C43

- Fifty pinned English website raws fully read and independently reviewed through ten shared rolling child slots. Fifty retrieval sources and twelve existing reciprocal concepts; no new concept. Catalog652=635website+17GitHub. Raw unchanged.
- Initial independent-review pass45/50; fifty full initial reviews and six bounded targeted reviews, no repeated full review or terminal rejection. Seven correction worker attempts include one rejected supplemental-quote handoff: supporting evidence was incorrectly placed in the primary-only quote list, then mechanically corrected without changing source content. Original failed evidence retained; no coordinator semantic amendment or review-schema repair.
- Fixed queries100/100 passed in thirteen disjoint groups, overlapping ingestion; no query source correction. Company/provider catalogs and counts aggregated once. Structural/typed close and timing evidence: `tracking/ingest/braintree/braintree-campaign-43/`.
- No collection, GitHub ingestion, code/rule/schema change, full unit suite, worktree, commit, push or next-campaign execution.

## [2026-10-07] ingest | Braintree website C42

- Fifty pinned website raws: 49 Docs and one In-Person, fully read and independently reviewed through ten shared rolling child slots. Fifty retrieval sources and thirteen existing reciprocal concepts; no new concept. Catalog602=585website+17GitHub. Raw unchanged.
- Initial independent-review pass34/50; fifty full initial reviews and sixteen bounded targeted reviews, no repeated full review. One coordinator stale-artifact handoff error caused an extra worker attempt without rereading; three review-schema handoffs were mechanically corrected without another review. Original evidence and failures remain retained.
- Fixed queries100/100 passed in thirteen disjoint groups, overlapping later ingestion. Group D required three single-line source amendments and affected-question rechecks; Group H's two illustrative-code observations were adjudicated nonblocking without source changes. Catalog/company counts aggregated once. Structural close and65-file typed validation passed. Audit and timing evidence: `tracking/ingest/braintree/braintree-campaign-42/`.
- No collection, GitHub ingestion, code/rule/schema change, commit, push or next-campaign execution.

## [2026-10-06] ingest | Braintree website C41

- Fifty pinned website raws: 25 In-Person, 24 Docs and one GraphQL landing guide; fully read and independently reviewed through ten shared rolling child slots. Fifty exact retrieval sources, eight existing reciprocal concepts and two new retrieval concepts promoted: [[braintree-in-person]] and [[braintree-in-person-custom-prompts]]. Catalog552=535website+17GitHub; raw unchanged.
- End-to-end first pass41/50; initial independent-review pass43/50. Fifty full initial reviews plus seven bounded targeted correction reviews, no repeated full review or coordinator semantic repair. Two initial quote-substring handoffs failed mechanically and were corrected before their first independent full review. Scope/enablement, raw contradictions, example input-versus-consumption and precise locators remain qualified.
- Fixed queries100/100 passed in thirteen disjoint groups, overlapping later ingestion. Company/provider source catalogs and counts updated once; provider-index routes include In-Person, Custom Prompts and separately scoped [[paypal-fastlane]]. Earlier deferred-edge observations are retained in audit reports and checked at close.
- Close evidence and timing: `tracking/ingest/braintree/braintree-campaign-41/`. No collection, GitHub ingestion, code/rule/schema change, commit, push or next-campaign execution.

## [2026-10-06] ingest | Node `braintree@3.40.0`

- Approved full additive/focused update from `3.39.0`, exact SHA `deb5227f1c4824b1f622115caf2ba4302134d375`; 20 changed retained files, 150 unchanged files hash-verified; historical changelog suffix identical.
- Broad local path-ID/token hardening and custom-ID compatibility warning; ACH same-day/standard search; refund surcharge announcement distinguished from unchanged options forwarding. TestingGateway and inherited Address/Dispute helper effects verified. No live payment or upstream test execution.
- Updated [[source-github-braintree-node]], [[changelog-github-braintree-node]], [[braintree-server-sdk]], company and provider catalog; older knowledge and source count preserved. Collection future-mode package-name collision with Ruby remains a separate script follow-up. No commit/push.

## [2026-10-05] ingest | Braintree website C40

- Fifty pinned website raws: 29 articles and 21 GraphQL guides, fully read and independently reviewed through ten shared rolling child slots. Fifty retrieval sources and eight existing reciprocal concepts promoted; no new concept. Catalog502=485website+17GitHub; raw unchanged.
- First pass35/50; fifty full initial reviews and fifteen targeted correction reviews, zero repeated full reviews or coordinator semantic repairs. Historical network dates/regions/actors, SSO/SCIM lifecycle, API input-versus-consumption, error conditions, fraud eligibility and legacy support conflicts remain qualified rather than resolved by inference.
- Fixed queries100/100 passed across thirteen disjoint groups. Incremental concept-before-source promotion overlapped ready queries with later ingestion; company/provider catalogs updated once at close. All primary hashes, canonical ownership, accepted content, approved reciprocal updates and raw/concept/index routes passed structural checks. Apple Pay's accepted candidate lacks a terminal newline; canonical differs only by that formatting terminator.
- Evidence, timing and final typed validation: `tracking/ingest/braintree/braintree-campaign-40/`. No collection, GitHub ingestion, rule/code change, commit, push or next-campaign execution.

## [2026-10-04] ingest | Braintree website C39

- Twenty website raws: eight NAB account/processor and twelve general disputes/risk/compliance pages, fully read and independently reviewed through ten shared rolling child slots. Twenty exact sources and seven existing concepts promoted; no new concept. Catalog452=435website+17GitHub; raw unchanged.
- First pass19/20; twenty full initial reviews plus one targeted review, no repeated full review or coordinator semantic repair. NAB chargeback-fee debit timing remains unresolved; the scoped fee-outcome exception is source-cited in disputes. BGN date gap and SRC availability/end-of-support conflict remain visible.
- Fixed queries40/40 passed; no wrong-provider audit, retrieval defect or source correction. Exact candidate equality, hashes, ownership, approved updates, reciprocal/raw/index routes and exhaustive catalogs/counts passed. Existing typed validation and final timing recorded under `tracking/ingest/braintree/braintree-campaign-39/`. No collection, GitHub ingestion, rule/code change, commit or push.

## [2026-10-04] ingest | Braintree website C38

- Twenty BR/Brazil and Moneris-account website raws fully read and independently reviewed through ten shared rolling child slots. Twenty exact source candidates and seven existing reciprocal concepts promoted; no new concept. Catalog432=415website+17GitHub; raw unchanged.
- First pass19/20; twenty full initial reviews plus one targeted review, no repeated full review or coordinator semantic repair. The corrected Moneris warning separates pre-settlement batch cutoff from post-settlement payout/bank timing without resolving the raw's distinct schedules.
- Candidate equality, hashes, unique ownership, approved updates, reciprocal/raw/index routes and exhaustive catalogs/counts passed. Fixed queries40/40 passed; an invalid historical Metronome groupA report was excluded and the exact Braintree group rerun. A bounded audit wording correction preserves the equal-split/final-remainder conflict; no source repair. Timing/evidence: `tracking/ingest/braintree/braintree-campaign-38/`. No collection, GitHub ingestion, rule/code change, commit or push.

## [2026-10-04] ingest | Braintree website C37

- Twenty website raws: two AIB authorizations, eight APAC, nine AU and Brazil overview, fully read and independently reviewed through ten shared rolling child slots. Catalog412=395website+17GitHub; six existing concepts updated, no new concept. Raw unchanged.
- Initial first pass20/20: twenty worker attempts and twenty full initial reviews; no retry, targeted/repeated full review, schema-rejected handoff, formatter repair or coordinator semantic repair.
- Fixed queries40/40 passed. AU fee-scope and country/state wording, APAC/AU event anchors, wallet-channel differences, SRC support conflict and AU report-eligibility/pricing boundaries remain discoverable and unresolved where appropriate. APAC banking-partner provisioning is distinct from AU/Brazil Braintree-funded account conditions. No current policy or individual execution/deposit proof inferred.
- Exact candidates, hashes, unique ownership, approved reciprocal updates, raw/concept/index routes, exhaustive catalogs/counts and28typed pages passed close checks. Evidence/timing: `tracking/ingest/braintree/braintree-campaign-37/`. No collection, GitHub ingestion, rule/code/schema change, commit or push.

## [2026-10-04] ingest | Braintree website C36

- Twenty AIB AF/BF website raws fully read and independently reviewed through ten shared rolling child slots. Catalog: 392 sources (375 website + 17 GitHub); six existing concepts updated, no new concepts. Raw unchanged.
- Initial first pass 18/20; twenty full initial reviews plus two targeted reviews, zero repeated full reviews, schema-rejected handoffs or formatter repairs. Bounded corrections exposed the BF pricing IC++ identification conflict and restored AF batching-to-confirm-settlement before post-settlement disbursement. No invented conflict resolution or coordinator semantic repair.
- Fixed queries 40/40 passed. AF/BF provisioning and funding distinctions, reconciliation-versus-funding event anchors and the existing SRC availability/end-of-support conflict remain explicit. Snapshot documentation is not proof of current bank policy or payment execution.
- Candidate equality, immutable hashes, unique primary ownership, approved updates, reciprocal/index routes, exhaustive catalogs/counts and 28 typed pages passed close checks. Timing and evidence: `tracking/ingest/braintree/braintree-campaign-36/`. No collection, GitHub ingestion, code/rule/schema change, commit or push.

## [2026-10-04] ingest | Braintree website C35

- Twenty Wells IC/Wells Flat website raws fully read and independently reviewed through ten shared rolling slots. Catalog: 372 sources (355 website + 17 GitHub); seven existing concepts updated, no new concepts. Raw unchanged.
- Initial first pass 17/20; twenty full initial reviews plus five targeted reviews, no repeated full review. Three initial corrections preserved dispute qualifications, currency reciprocal navigation and tax-exempt-status-field meaning. One later Marketplace handoff was rejected for missing suggestion quote indexes and corrected within the three-attempt limit.
- Final queries 40/40. Original Group B failure retained: Marketplace round-down instructions conflict with linked pricing nearest-unit rounding. Both sources now link the fully read counterpart evidence, and [[braintree-marketplace]] preserves the unresolved warning. No invented current-account policy; targeted promotion/route recheck closes the affected queries.
- Candidate equality, raw hashes, unique primary ownership, approved concept updates, reciprocal/index routes, exhaustive catalogs/counts and existing typed validation passed. Timing and evidence: `tracking/ingest/braintree/braintree-campaign-35/`. No collection, GitHub ingestion, code/rule/schema change, commit or push.

## [2026-10-04] ingest | Braintree website C34

- Twenty pinned website raws: seven Chase processor articles, seven Adyen processor articles and six account/refund/security guides, fully read and independently reviewed using ten shared rolling child slots. Catalog: 352 sources (335 website + 17 GitHub). New [[braintree-at-most-once-processing]] and [[braintree-account-updater]] retrieval hubs; processor articles remain Braintree-owned evidence, separate from Orchestration and independent provider authority.
- First pass 19/20; twenty initial full reviews and one targeted review, no repeated full review or format repair. Chase bank-change wording was narrowed from an unsupported categorical no-API assertion to the documented Control Panel upload route; all other candidate content stayed unchanged.
- Final fixed-query result 40/40. A missing provider-index link to [[payment-reconciliation-reporting]] was repaired mechanically; original E failure and A missed-edge correction are retained with targeted route/hash rechecks. No source semantic rewrite or extra full raw reanalysis. All candidate bytes, immutable raw hashes, unique ownership, approved updates, reciprocal routes, catalogs/counts and 30 typed pages passed close checks.
- Timing and reports: `tracking/ingest/braintree/braintree-campaign-34/`. Shared catalogs/counts/logs aggregated once; no collection, GitHub ingestion, code/schema/validator change, commit or push. Concurrency rule change was separately authorized before execution.

## [2026-10-04] ingest | Braintree website C33

- Twenty pinned website raws (eight Orchestration guides and twelve Forward API references) fully read, independently reviewed and promoted through five shared rolling child slots. Catalog: 332 sources (315 website + 17 GitHub). New [[braintree-orchestration]] retrieval hub distinguishes provider-level operation ownership from destination-qualified rules and [[braintree-forward-api]].
- First-review pass 15/20; twenty initial full reviews plus five targeted reviews, no repeated full review. Bounded corrections preserved Stripe capture/reconciliation qualifications, EBANX Nigeria partial-capture conflict, dLocal duplicate-retry/Turkey decimal conflict and main route, endpoint-name-to-config selection and related navigation, and example-versus-schema scope for tokenization errors.
- Five dispatch-order query groups passed 40/40, overlapping ongoing ingest. A nonblocking FlexFactor Testing environment label was recorded; query answers followed the raw without inferring sandbox. Raw hashes and contents remain unchanged; destination documents remain Braintree-hosted snapshot evidence, not independent destination-provider authority or execution/settlement/funding proof.
- Coordinator aggregated source catalogs/counts and logs once; exact accepted candidates, approved concept updates, reciprocal evidence/navigation, unique canonical ownership, exhaustive catalogs and touched typed pages are checked at close. Evidence: `tracking/ingest/braintree/braintree-campaign-33/`. No collection, GitHub ingestion, code/rule/schema/validator change, commit or push.

## [2026-10-04] ingest | `braintree-android@5.33.0`

- Approved serial delta from 5.32.0 at SHA 04b82bbb1cb49e3a5ad44bac920704ba03c99317: Compose CardFields/controller, nonce/server handoff, shared input validation and presentation. Documented merchant-owned validation/submission gating, saveable number/expiration/CVV state, no submit clearing and default ViewModel ownership caveats; no security/runtime guarantees.
- Updated [[braintree-android-sdk]], [[source-github-braintree-android]], [[changelog-github-braintree-android]], company and index. No new source pages; counts unchanged. Focused reading approved for this release only; 398 current and 390 prior file hashes verified, 382 unchanged files. Older history and dependency gaps preserved. No Android build/UI/payment test, collection/policy change, commit or push.

## [2026-10-04] ingest | Braintree website C32

- Twenty pinned Extend OAuth and Forward API website guides fully read, independently reviewed and promoted through five shared rolling child slots. Catalog: 312 sources (295 website + 17 GitHub). New retrieval hubs: [[braintree-extend-oauth]] and [[braintree-forward-api]]; existing Auth/platform/SDK source ownership preserved.
- First-review pass 16/20; twenty initial full reviews plus four bounded targeted reviews, no repeated full review. Corrections preserved destination-dependent encryption, the literal unverified Android scheme, PGP key identity versus trust authority and factual-versus-navigation provenance, and an incomplete Shared Vault cloning qualification.
- Five fixed query groups passed 40/40. Raw immutable; destination-provider guides remain Braintree-hosted evidence, not current Adyen/Stripe/Hyperwallet/Worldpay authority or execution proof. Snapshot beta, production eligibility, security and platform/version boundaries remain visible.
- Coordinator aggregated company/index/log/count once, repaired the stale website-count prose and checked reciprocal evidence/catalog routes. Reports and close evidence: `tracking/ingest/braintree/braintree-campaign-32/`. No collection, GitHub ingestion, code/rule/schema/validator change, commit or push.

## [2026-10-04] ingest | `braintree-android@5.32.0`

- Approved serial delta from 5.31.0 at SHA 2695a481d8cd56a3d6db379297e6682663d2c94e: optional campaign IDs, beta Shopper Insights errors/expiry, conditional Venmo commonId fallback and registry/lifecycle Google Pay constructor. Documented caller responsibilities and documentation-only scheme changes; older history and Browser Switch discrepancy preserved.
- Updated [[braintree-android-sdk]], [[source-github-braintree-android]], [[changelog-github-braintree-android]], company and index. No new source pages; source count unchanged. Focused reading approved for 5.32.0 only; 390 current and 388 prior file hashes verified, 367 unchanged files. No build/payment test, commit or push. 5.33.0 remains awaiting approval.

## [2026-10-04] ingest | `braintree-android@5.31.0`

- Approved serial delta from 5.30.0 at SHA 438d33ac42c92ca7489c3fec3b45d088a75a8361: automatic PayPal app-switch device context under installed-app/resolution and app-link gates; nonce/server flow unchanged. Preserved Browser Switch 3.6.0 release-note versus 3.5.1 dependency-document mismatch and privacy/runtime limits.
- Updated [[braintree-android-sdk]], [[source-github-braintree-android]], [[changelog-github-braintree-android]], company and index; historical baseline preserved. Source count unchanged: 292 (275 website + 17 GitHub). Focused reading approved; both 388-file snapshot hashes verified. No build/payment test, commit or push. 5.32.0/5.33.0 remain awaiting approval.

## [2026-10-04] ingest | Braintree website C31

- Twenty pinned Local Payment Methods website guides fully read, independently reviewed and promoted through five shared rolling child slots. Catalog: 292 sources (275 website + 17 GitHub). Routes: [[braintree-index]], [[braintree-payment-methods]], [[braintree-ios-sdk]] and [[braintree-server-sdk]].
- First-review pass 14/20; twenty initial full reviews plus six bounded targeted reviews, no repeated full review. Corrections retained relevant webhook/GraphQL and currency/lifecycle conflicts, an iOS sample defect and supporting-raw provenance. An iOS reviewer provenance-rule misinterpretation was corrected within the existing review, without another worker attempt or full rereview.
- Preserve concrete method/platform/version, limited-release and historical certificate qualifications; client nonce/notification is not settlement or funding. Sparse native Pay Upon Invoice routes contain JavaScript-only availability notices, not native integration procedures. GrabPay's seller-country conflict remains unresolved.
- Raw unchanged; coordinator owns canonical/shared/state writes. Forty fixed questions and final close evidence are recorded under `tracking/ingest/braintree/braintree-campaign-31/`. No collection, GitHub ingest, scheduler/schema/validator change, commit or push.

## [2026-10-04] ingest | `braintree-ios@7.13.0`

- Serial delta from 7.12.0: declared iOS 15 floor, PayPal return background task/cancellation mapping and compatibility changes. Apple Pay recurring metadata remains iOS 16+; error code 15 alone does not prove OS expiry. Updated cumulative source/changelog/concept/company/index, preserving all history and count 272. Focused reading approved; no build/payment test, commit or push.

## [2026-10-04] ingest | `braintree-ios@7.12.0`

- Serial delta from 7.11.0: upstream Xcode/iOS 27 support statement, PayPalMessages 2.0.0, unchanged model relocations and Amex SwiftUI demo handoff. Source history preserved; concept/company/index updated; count remains 272. Focused reading approved; no binary/build/payment proof, commit or push.

## [2026-10-04] ingest | `braintree-ios@7.11.0`

- Serial delta from 7.10.0: remote PayPalRisk 5.6.0 packaging, signing-fix release notes and dynamic/Carthage embedding guidance. Updated source/changelog/concept/company/index; count unchanged: 272. Focused reading approved; no binary/build/payment proof, commit or push.

## [2026-10-04] ingest | `braintree-ios@7.10.0`

- Delta from 7.9.0: campaign context, optional recommendation expiry, vaulted Venmo externalID fix and SwiftUI demos. Preserved baseline and immutable raw. Updated [[braintree-ios-sdk]], [[source-github-braintree-ios]], [[changelog-github-braintree-ios]], company and index. Source count unchanged: 272 (255 website + 17 GitHub). No build/payment test, commit or push.

## [2026-10-04] ingest | Braintree website C30

- Ten pinned Premium Fraud Management Tools guides and Node testing/transaction-response references fully read, independently reviewed and promoted through five shared rolling child slots. Catalog: 272 sources (255 website + 17 GitHub). Routes: [[braintree-index]], [[braintree-fraud-tools]], [[braintree-chargeback-protection]] and [[braintree-server-sdk]].
- First-review pass 6/10; ten initial full reviews plus four bounded targeted reviews, no repeated full review. Corrections preserved concept identity, actual dated navigation and unresolved named-product bypass conflict. One server worker handoff was mechanically rejected because supporting-document quotes occupied primary-only quote slots; the next bounded handoff fixed the receipt without rewriting its corrected source.
- Raw unchanged; coordinator owns canonical/shared/state writes. Five fixed query groups and final closure evidence are recorded under `tracking/ingest/braintree/braintree-campaign-30/`. No collection, GitHub ingest, scheduler/schema/validator change, commit or push.

## [2026-10-02] ingest | Braintree website C29

- Ten pinned 3DS overview/advanced-options/Rules Manager and checkout UI/Hosted Fields website pages fully read, independently reviewed and promoted through five shared rolling child slots. Catalog: 262 sources (245 website + 17 GitHub). See [[braintree-index]], [[braintree-3d-secure]], [[braintree-web-sdk]] and [[braintree-web-drop-in]].
- First full-review pass 8/10; ten initial full reviews plus two bounded targeted reviews, no repeated full review. Both corrections added the consequential fraud-liability warning for advanced-info risk assessments. Fixed five-group query audit passed 20/20 questions.
- Preserved authentication-versus-payment boundaries, conditional liability, issuer discretion, platform/version and policy/client execution distinctions, sparse upgrade route/body conflict and flattened checkout table limits. Raw unchanged; coordinator owns canonical/shared/state writes. Closure and comparative timing: `tracking/ingest/braintree/braintree-campaign-29/`. No collection, GitHub ingest, new scheduler/schema/validator, commit or push.

## [2026-10-02] ingest | Braintree website C28

- Ten pinned card-server/testing/partial-settlement, native/browser Drop-in and Hosted Fields website pages were fully read, independently reviewed and promoted. The catalog now contains 252 sources (235 website + 17 GitHub), with retrieval routes through the existing provider concepts and [[braintree-index]].
- First-review pass 9/10; ten initial full reviews plus one targeted review, no repeated full review. The five fixed query groups passed 20/20 questions. Partial settlement required a bounded correction to preserve the guide-versus-request refund-authority conflict and link the new guide without replacing the older request reference.
- Preserved browser Drop-in lifecycle disagreement, native Drop-in/modular SDK version boundaries, recurring Vault Manager warning, fraud-tool coordination, iOS v7 unsupported/alternative-route notices and snapshot-only evidence. Raw is unchanged. Existing timing and closure artifacts are under `tracking/ingest/braintree/braintree-campaign-28/`; a transient pending-init thread reduced available capacity before reuse for an approved query audit. No collection, GitHub ingest, code/rule change, commit or push of C28.

## [2026-10-02] ingest | Braintree website C27

- Ten pinned website sources were fully read, independently reviewed and promoted: Android/iOS client-SDK migration and setup, two mobile tokenization-key variants, credit-card overview/configuration and two native credit-card client guides. The catalog now contains 242 sources (225 website + 17 GitHub), with routes through [[braintree-android-sdk]], [[braintree-ios-sdk]], [[braintree-payment-methods]], [[braintree-payment-platform]] and [[braintree-index]].
- First-review pass 8/10; ten initial full reviews plus two targeted reviews, no repeated full review. The fixed five-group query audit passed 20/20 questions. iOS migration preserved the separate exact-SHA PayPal (web) replacement authority rather than treating a lossy website label as disproof. Card overview retains the JavaScript v3 Card Fields/Hosted Fields boundary instead of generalizing unversioned guidance.
- Preserved mobile certificate/version tensions, SDK/client-server scope and historical support qualifications. Default navigation remains purpose-fit rather than copied specification detail. Operational timing and close evidence are under `tracking/ingest/braintree/braintree-campaign-27/`; role windows overlap, and raw volume differs from C26. No raw collection, GitHub ingest, code/rule change, commit or push of C27.

## [2026-10-02] ingest | Braintree website C26

- Ten pinned website pages were fully read, independently reviewed and promoted: six Braintree Auth client-side/branding variants, three client-SDK deprecation-policy variants and the JavaScript v3 migration guide. The capsule now catalogs 232 sources: 215 website plus 17 GitHub. See [[braintree-auth]], [[braintree-web-sdk]], [[braintree-ios-sdk]], [[braintree-android-sdk]] and [[braintree-index]].
- Eight initial reviews approved; two bounded corrections passed targeted review. Ten full and two targeted reviews, with no repeated full semantic review. The fixed five-group query audit passed 20/20 questions. Initial roles used the concise shared role entry; a warnings string-array handoff defect was repaired before acceptance without reanalysis. No eligible list-format repair was needed, so this campaign does not establish its live time saving.
- Closed in 31m29s; 16 touched typed pages validated, exact approved-candidate equality and immutable raw hashes preserved, complete catalog/reciprocal/count checks passed. Zero canonical coordinator repairs. C25 took 46m56s but had different pages and an interruption, so the observed 33% reduction is not a strict A/B attribution.
- Preserved the iOS callback trusted-source prose/code conflict, historical mobile certificate notices, client/server and SDK variant boundaries, required-versus-recommended branding conditions, JavaScript/iOS lifecycle policy and Android capture's missing category definitions. Website snapshots do not establish current support or GitHub implementation parity. Timing and closure evidence: `tracking/ingest/braintree/braintree-campaign-26/`. No raw collection, GitHub ingest, code/rule change, commit or push was authorized by this execution.

## [2026-10-02] ingest | Braintree website C25

- Ten pinned Braintree Auth core guides were fully read, independently reviewed and promoted as separate retrieval sources. The capsule now routes to 222 sources: 205 website plus 17 GitHub, excluding changelogs. See [[braintree-auth]] and [[braintree-index]].
- Seven first full reviews approved; three jobs required bounded semantic corrections, and one of those needed an additional newline-format correction. Ten full reviews and four targeted reviews were accepted. The fixed five-group query audit passed 20/20 navigation and detail questions. One coordinator catalog-marker repair changed no source meaning.
- Preserved the closed-beta snapshot scope, OAuth permissions and credential lifecycle, merchant/platform roles, test-versus-production and underwriting boundaries, scope-count inconsistency and Amex qualification. A session interruption required recovery of three outstanding roles from trusted orders; elapsed time is not uninterrupted throughput. Timing investigation and closure evidence are under `tracking/ingest/braintree/braintree-campaign-25/`. No raw collection, GitHub ingest, code/rule change, commit or push was performed.

## [2026-10-02] ingest | Braintree website C24

- Ten pinned recurring-billing pages (nine articles and one Node subscription response reference) were fully read, independently reviewed, and promoted as separate retrieval sources. The Braintree capsule now routes to 212 sources: 195 website plus 17 GitHub, excluding changelogs. See [[braintree-recurring-billing]] and [[braintree-index]].
- All ten first reviews approved. The fixed five-group query audit passed 20/20 navigation and detail questions. One coordinator-only duplicate concept route was removed during mechanical close; no source fact was changed.
- Article guidance, Node implementation guides and request/response references remain distinct. The existing Marketplace/recurring-billing compatibility conflict remains unresolved; collected documentation does not establish current merchant enablement. Closure evidence is under `tracking/ingest/braintree/braintree-campaign-24/`. The campaign spanned an interruption, so wall-clock elapsed time is not an ingestion-throughput benchmark. No raw collection, GitHub ingest, code/rule changes, commit or push were authorized by C24 execution.

## [2026-09-30] ingest | Braintree website C23

- Ten pinned Marketplace article and developer-guide pages were fully read, independently reviewed and promoted as separate retrieval sources. The Braintree capsule now routes to 202 sources: 185 website plus 17 GitHub, excluding changelogs. See [[braintree-marketplace]] and [[braintree-index]].
- Five initial reviews approved; five requested bounded corrections and passed targeted review on unchanged raw hashes. The corrections preserved registered-business requiredness, funding follow-up and webhook warnings, and the unresolved recurring-billing conflict across the Marketplace and recurring-billing pages.
- The fixed five-group query audit passed 20/20 navigation and detail questions. Local closure evidence is under `tracking/ingest/braintree/braintree-campaign-23/`; no raw collection, GitHub ingest, or code/rule changes were authorized. Commit and push were approved separately after campaign close.

## [2026-09-30] ingest | Braintree website C22

- Ten collected PayPal article/JavaScript-v3 guide pages were fully read, independently reviewed and promoted. The Braintree capsule now routes to 192 sources: 175 website plus 17 GitHub, excluding changelogs.
- Three initial reviews approved; seven requested bounded corrections and passed targeted review on unchanged pinned raw hashes. The sources keep PayPal disputes, setup, processing, funding, vaulting, data sharing, Pay Later and messaging in separate retrieval routes.
- Two Pay Later pages collected on the same date give different US/Australian offer tables; reciprocal warnings preserve both without choosing current terms. The Messaging JavaScript v3 URL's retained body discusses native iOS/Android applicability and Drop-in exclusion, not a JavaScript v3 implementation procedure.
- No raw collection, GitHub ingest, code/rule changes, commit or push were authorized by C22. Closure evidence is in `tracking/ingest/braintree/braintree-campaign-22/quality-audit.md` and `retrospective.md`.

## [2026-09-29] ingest | braintree/web-sdk-github-actions `default-branch@e9c8ae9`

- User-approved full baseline, work item `github-4776aefdf1eeb1056827`, exact SHA `e9c8ae99ae5365f91f8e5372ae2d9d2dc7a427e0`. Read all 28 retained files (76,720 bytes), manifests and attachment; read Braintree context fully and root-log relevant history/insertion area under the explicitly approved focused-context exception.
- Added cumulative source, separate commit changelog and provider release-automation concept. Recorded preparation/publication separation, prerelease controls, PR behavior, CI/Jira/cleanup/Confluence contracts, README contradictions, confirmed change-check shell syntax error and dry-release artifact mismatch.
- Preserved immutable raw, excluded-bundle/older-pinned-action limits and independent SDK histories. No upstream workflow, installation, build, release or payment flow executed. Syntax-only `bash -n` failed on the retained malformed block as recorded; this is not a collection failure.
- Company and index now cover 182 sources: 165 website plus 17 GitHub summaries, excluding changelogs. Existing website campaign and unrelated session changes were preserved. No commit or push performed.

## [2026-09-29] ingest | Braintree website C21

- Ten collected payment-method guides were fully read, independently reviewed and promoted: ACH, Venmo, Apple Pay, Google Pay, Local Payment Methods, Secure Remote Commerce, PayPal Credit, UnionPay, PayPal Pay Later Offers and SEPA Direct Debit. Braintree now routes to 181 sources = 165 website + 16 GitHub, excluding changelogs.
- Seven first reviews approved; three requested bounded quote or modality corrections and passed targeted review on unchanged pinned raw hashes. Five fixed query groups passed 20/20 navigation/detail questions. The sources preserve the ACH voiding, SRC support-status and UnionPay deprecation/limited-release tensions; these snapshots do not establish current support or eligibility. The C21 audit record is in `tracking/ingest/braintree/braintree-campaign-21/quality-audit.md` and `query-audit-a.md` through `query-audit-e.md`.
- No raw pages, GitHub work items, code, rules, root index or root log were changed by C21. Campaign approval did not authorize commit, push or another campaign.

## [2026-09-27] ingest | Braintree website C20

- Ten collected fraud-tool and Control Panel security pages were fully read, independently reviewed and promoted. Braintree now routes to 171 sources = 155 website + 16 GitHub, excluding changelogs.
- Eight first reviews approved; two requested bounded wording or eligibility corrections and passed targeted review on unchanged raw hashes. The five fixed query groups answered 20/20 navigation/detail questions. Their gap sweep exposed an unresolved conflict about Chargeback Protection bypass support between two collected Braintree pages; [[braintree-chargeback-protection]] preserves both raw routes without choosing one as current guidance. The selected chargeback page's indemnity wording also remains explicitly unresolved.
- No raw pages, GitHub work items, code or rules were changed by C20. See `tracking/ingest/braintree/braintree-campaign-20/quality-audit.md` and `query-audit-a.md` through `query-audit-e.md` for closure evidence. C20 does not authorize a commit, push or C21.

## [2026-09-27] ingest | Braintree website C19

- Ten collected Getting Started and Data Migration pages were fully read, independently reviewed and promoted. Braintree now routes to 161 sources = 145 website + 16 GitHub, excluding changelogs.
- Seven first reviews approved; three requested bounded quote/route corrections and were approved by targeted re-review on unchanged raw hashes. The fixed five-group query audit answered 20/20 navigation/detail questions. Payment Methods preserves its own Visa Click to Pay/SRC support-status conflict; data-migration pages remain distinct inbound, outbound and public-key routes.
- No raw pages, GitHub work items, code or rules were changed by C19. See `tracking/ingest/braintree/braintree-campaign-19/quality-audit.md` and `query-audit-a.md` through `query-audit-e.md` for close evidence. C19 execution itself does not authorize commit, push or C20.

## [2026-09-27] ingest | Braintree website C18

- Ten collected Control Panel administration and Vault pages were fully read, independently reviewed and promoted. The company and provider index now route to 151 sources = 135 website + 16 GitHub, excluding changelogs.
- Five initial reviews requested bounded corrections; five targeted retries passed on unchanged raw hashes. The fixed five-group query audit answered 20/20 navigation/detail questions. Group C exposed different collected password minimums (14 characters in general user management, 7 in the Log In with PayPal disablement flow); an independent narrow review approved paired unresolved-conflict warnings and reciprocal raw provenance on both sources.
- No raw pages, GitHub work items, code or rules were changed by C18. See `tracking/ingest/braintree/braintree-campaign-18/quality-audit.md` and `query-audit-a.md` through `query-audit-e.md` for closure evidence. C18 execution itself does not authorize a commit, push or next campaign.

## [2026-09-27] ingest | braintree-web `3.146.0`

- Full additive ingest at `893d4e786f4161c3b96c5d34425752c5b63ff84d`, with the user's one-time focused-reading exception. Preserved all `3.143.0` through `3.145.0` knowledge.
- Reviewed changed implementation/content, prior behavior and affected dependencies; verified 665 snapshot file hashes, 320 unchanged files and unchanged older changelog history. Added and fully read the immutable exact-SHA `.storybook/utils/sdk-config.ts` supplement and canonical work-item attachment.
- Recorded v6 View/Edit Saved Payment, preferred-token/nonce/GraphQL-field distinctions, sandbox credential/static-token caveats, presentation forwarding, Hosted Fields guard and frame-target changes. Updated existing concepts, source/changelog, company and index; source count is unchanged.
- No upstream tests or live payment flow executed. No commit/push. Details: [[source-github-braintree-web]] and [[changelog-github-braintree-web]].

## [2026-09-27] ingest | Braintree website C17

- Ten collected Control Panel pages were independently read, reviewed and promoted: eight Reporting articles plus general Webhooks and select-partner Audit Webhooks. The company and provider index now route to 141 sources = 125 website + 16 GitHub, excluding changelogs.
- Five initial full reviews requested bounded corrections; five targeted retry reviews approved them. A separate Webhooks worker handoff used an invalid status value, was rejected by the runtime, and succeeded on its second attempt before its first full semantic review. No failed page was silently promoted.
- Fixed query audit: 20/20 questions pass across five groups. Groups A/B exposed a same-collection country-eligibility contradiction between Reporting Overview and the dedicated Transaction-Level Fee Report. A narrow independent review approved reciprocal warnings and opposing-raw provenance on both sources; neither snapshot is treated as current eligibility. See `tracking/ingest/braintree/braintree-campaign-17/quality-audit.md` and `retrospective.md`.
- The campaign crossed a model-usage-limit interruption, so wall-clock elapsed time is not a throughput benchmark. C17 did not edit raw, collect pages, ingest GitHub work, change code/rules, commit or push.

## [2026-09-23] ingest | Braintree website C16

- Ten collected website pages independently read, reviewed and promoted: Transaction Lifecycle and nine Control Panel transaction articles covering Managing Authorizations, Email Receipts, BINs, Duplicate Checking, Create, Clone, Gateway Rejections, Transaction Issues and Descriptors.
- Initial content approvals 9/10. Email Receipts needed one bounded manual-versus-merchant-built wording correction, approved by targeted diff/context review; no full retry review. The Issues source preserves the missing investigation-workflow evidence; authorization-region statements remain explicitly conflicted.
- Approved reciprocal routes were added to existing concepts. Company and provider index cover 131 sources = 115 website + 16 GitHub, excluding changelogs.
- Fixed 20-question audit, mechanical close and timings: `tracking/ingest/braintree/braintree-campaign-16/quality-audit.md` and `retrospective.md`. This entry records promotion, not an additional close gate.
- No raw edits, collection, GitHub ingest, code/rule changes, commit or push were authorized by C16 execution; unrelated shared-checkout changes preserved.

## [2026-09-23] ingest | Braintree website C15

- Ten website sources independently read, reviewed and promoted: Best Practices,
  Authorization Responses, Exceptions, Result Objects, Server SDK Deprecation
  Policy, Server SDK Migration Guide, Upgrade, Settlement Responses, AVS/CVV
  Responses and Merchant Advice Codes.
- Initial content approvals9/10; one Best Practices timeout-scope correction
  received targeted diff/context review. No full retry review. Historical SDK
  scope, pending-versus-settled outcomes and card-network retry constraints were
  preserved; routine code tables remain behind exact raw locators.
- Approved reciprocal retrieval routes were added to existing concepts. Company
  and provider index cover121 sources=105 website+16 GitHub, excluding changelogs.
- Fixed query audit, mechanical close and timings are in
  tracking/ingest/braintree/braintree-campaign-15/quality-audit.md and
  retrospective.md. This entry records promotion, not an extra close gate.
- No raw edits, collection, GitHub ingest, code/rule changes or next campaign
  during C15 execution. Commit/push require a separate authorization; unrelated
  shared-checkout changes were preserved.

## [2026-09-22] ingest | Braintree website C14

- Ten website guides/references independently read, reviewed and promoted:
  Recurring Billing Manage, Testing and Go Live, Create, Overview and Plans;
  Transactions Guide; Disbursement, Sub-merchant Account, Test and Braintree
  Auth Webhooks.
- Initial worker handoffs10/10; first content approvals6/10. Four bounded
  corrections received targeted review: charge-or-credit proration, indefinite
  Past Due retry/status grounding, plan-name terminology, and Node.js request
  field versus prose-label naming. No full retry review.
- Four existing concepts received approved routes. One already-approved
  two-heading Manage suggestion was normalized into its exact named snippets
  with reviewer confirmation; no receipt or semantic rewrite.
- Company/index cover111 sources=95 website+16 GitHub, excluding changelogs.
  Website documentation and exact-SHA implementation evidence remain separate.
- Fixed query audit, mechanical-close evidence and actual timings are in
  tracking/ingest/braintree/braintree-campaign-14/quality-audit.md and
  retrospective.md. This entry records promotion, not an extra close gate.
- No raw edits, collection, GitHub ingest, code/rule changes, commit/push or
  next campaign performed by C14. Unrelated shared-checkout changes preserved.

## [2026-09-21] ingest | Braintree website C13

- Ten website request references independently read/reviewed and promoted:
  Subscription Create/Update; Transaction Search, Submit For Partial Settlement,
  Adjust Authorization, Clone, Hold In Escrow, Release From Escrow, Cancel
  Release; Transaction Line Item Find All.
- Initial worker handoffs10/10; first content approvals9/10. One bounded
  supporting-evidence/reciprocal-conflict correction received targeted review;
  no full retry review. Preserved payment-method/Marketplace qualifications,
  consequential warnings, attempted outcomes and damaged-rendering boundaries.
- The partial-settlement eligibility conflict remains unresolved and linked
  from both the new partial-settlement and existing ordinary-settlement sources.
  The latter received one exact reviewer-approved warning, not a broad rewrite.
- Two existing concepts received approved retrieval routes. Company/index
  cover101 sources=85 website+16 GitHub, excluding changelogs.
- Query/mechanical-close evidence and timings are in
  tracking/ingest/braintree/braintree-campaign-13/quality-audit.md and
  retrospective.md; this entry records promotion, not a separate close gate.
- No raw edits, collection, GitHub ingest, code/rule changes, commit/push or
  next campaign performed by C13.

## [2026-09-21] ingest | Braintree website C12

- Ten independent website sources promoted: Dispute Add Text Evidence,
  Merchant Account Create/Create For Currency/Update/All/Find, Grant API/OAuth/
  Local Payment Methods Webhooks and Settlement Batch Summary Generate.
- Initial worker handoffs10/10; initial content approvals9/10. One bounded
  navigation/wording correction received targeted review; no full retry or
  coordinator semantic repair. Retained access/status, beta/environment,
  event/action and report-versus-settlement boundaries.
- Four existing concepts received approved retrieval routes; no new concept.
  Company/index cover91 sources=75 website+16 GitHub, excluding changelogs.
- Query/mechanical-close results and timings are recorded in
  tracking/ingest/braintree/braintree-campaign-12/quality-audit.md and
  retrospective.md. This entry records promotion, not an extra close gate.
- No raw edits, collection, GitHub ingest, code/rule changes, commit/push or
  next campaign performed by C12.

## [2026-09-21] ingest | Braintree website C11

- Ten website references independently read/reviewed and promoted: Search Fields/
  Results, Customer Search, Credit Card Verification Search, Dispute Accept/
  Finalize/Find/Search/Remove Evidence and Document Upload Create.
- Initial worker handoffs10/10; initial content approvals9/10. One bounded local
  navigation-link correction received targeted review; no full retry/rereview
  or coordinator semantic repair. Preserved access/status/refund warnings,
  damaged rendering and upload-versus-submission boundaries.
- Two existing concepts received approved retrieval routes. Company/index cover
  81 sources=65 website+16 GitHub, excluding changelogs. No new concept.
- Query/mechanical-close results and timings are in
  `tracking/ingest/braintree/braintree-campaign-11/quality-audit.md` and
  `retrospective.md`; this entry records promotion, not a separate close gate.
- No raw edits, collection, GitHub ingest, code/rule changes, commit/push or
  next campaign performed by C11.

## [2026-09-21] ingest | Braintree website C10

- Ten independently read/reviewed Node references promoted: Payment Method
  Create/Update/Grant/Revoke, Subscription Search/Retry Charge, Transaction/
  Account Updater/Fraud Protection Webhooks and Address Find.
- Initial worker handoffs10/10 accepted; initial content reviews9/10 approved.
  One bounded AVS/CVV warning correction received targeted review; no full
  analysis retry, full rereview or coordinator semantic repair.
- Two existing concepts received approved reciprocal retrieval routes. Company
  and index cover71 sources:55 website+16 GitHub, excluding changelogs.
- Query audit, mechanical-close results and actual timings are recorded in
  `tracking/ingest/braintree/braintree-campaign-10/quality-audit.md` and
  `retrospective.md`; this entry records promotion, not an independent close gate.
- No raw edits, collection, GitHub ingest, code/rule changes, commit/push or
  next campaign authorized or performed by C10.

## [2026-09-20] ingest | braintree-web-drop-in `1.48.0`

- User-approved delta from `1.47.0` to `1.48.0`, work item `github-d83a391d04b7021d0ef7`, exact SHA `5e6de786a463598b4583a657acbd5cafee72dbf9`.
- Read all 13 assigned paths completely and prior affected implementation; both 86-file snapshot inventories passed size/hash checks. Four retained files changed, 82 unchanged; excluded lockfile/test changes were reviewed in the diff, not executed.
- Added card-label numeric conversion/truncation/padding and malformed-input limitations; retained `innerHTML`, unchanged runtime dependencies, and all `1.47.0` history.
- Preserved the September-versus-October lifecycle conflict and flagged the September 10 release after its unchanged September 1 no-updates notice. Updated source, changelog, concept, company, reciprocal website warning, and index; no new source page or source-count increment.
- No upstream suite, browser checkout, or payment transaction run. Details: [[source-github-braintree-web-drop-in]] and [[changelog-github-braintree-web-drop-in]].

## [2026-09-20] ingest | Braintree website C09

- Ingested five independently read/reviewed Node references: Plan Update/Create/
  Find, Add-on All and Discount All. Initial worker handoffs5/5 accepted; initial
  content reviews5/5 approved. No format/semantic retries or full/targeted rereviews.
- Preserved merchant recurring-billing prerequisite, destructive modification-token
  omission warning, qualified override/trial effects and missing-name/code evidence.
  No inferred propagation to existing subscriptions. Kept Node result access and
  linked Ruby navigation distinct; listing does not establish creation/application.
- One existing server-SDK concept received five approved reciprocal routes.
  Company/index cover61 sources:45 website plus16 GitHub summaries, excluding
  changelogs. No new concept, parameter inventory or validation mechanism.
- Audit/timing records: `tracking/ingest/braintree/braintree-campaign-09/`.
  Fixed query audit10/10 PASS, no extra selected raw reads or post-audit repairs;
  mechanical close and8 typed pages passed. Operational closure12m40s.
  No collection, raw edits, GitHub ingest, runtime/rule changes, commit/push or
  following campaign executed.

## [2026-09-20] ingest | Braintree website C08

- Ingested five independently read/reviewed Node Credit Card references: Update,
  Create, Expiring Between, Find and Delete. Initial worker handoffs5/5 accepted;
  initial content reviews5/5 approved. No format/semantic retries, full rereviews,
  targeted rereviews or coordinator semantic repairs.
- Preserved qualified PCI advisory/recommendation language, nonce versus raw-card
  precedence and conditional verification; no current compliance conclusion.
  Retained Expiring Between's missing object label, incomplete/mismatched stream
  example and unspecified date inclusivity/timezone semantics without repair to raw.
- One existing server-SDK concept received five approved reciprocal routes.
  Company/index cover56 sources:40 website plus16 GitHub summaries, excluding
  changelogs. No new concept, schema expansion or new validation mechanism.
- Audit and stage timing: `tracking/ingest/braintree/braintree-campaign-08/`.
  Fixed query audit10/10 PASS, no extra selected raw reads or post-audit repairs;
  mechanical close and8 typed pages passed. Operational closure12m41s.
  No collection, GitHub ingest, runtime/rule changes, commit/push or next campaign.

## [2026-09-20] ingest | Braintree website C07

- Ingested five independently read/reviewed website snapshots: Address Create,
  Address Update, Address Delete, Plan All and Dispute Webhooks. Initial worker
  handoffs 5/5 accepted; initial content reviews 5/5 approved. No format/semantic
  retries, full rereviews, targeted rereviews or coordinator semantic repairs.
- Retained customer-scoped address identity and creation limits, address deletion's
  payment-method-reference effect, listing-versus-creation distinctions and dispute
  event qualifications. The collected dispute attribute's missing label remains
  explicitly unresolved; no payload reconstruction or raw edit.
- Three existing concepts received approved reciprocal routes. Company/index now
  cover 51 cumulative sources: 35 website plus 16 GitHub summaries, excluding
  changelogs. One fresh native spawn hit thread limit; the same persisted order
  continued on an idle same-model worker without duplicate dispatch.
- Audit and timing evidence: `tracking/ingest/braintree/braintree-campaign-07/`.
  Fixed query audit10/10 PASS; no extra selected raw reads or post-audit repair.
  Mechanical close and10 touched typed pages passed. Operational closure12m58s;
  shorter raw mix means this is not a controlled speed comparison with C06.
  No collection, GitHub ingest, code/rule changes, commit, push or next campaign.

## [2026-09-20] ingest | Braintree website C06

- Ingested Customer Update, Transaction Find, Subscription Cancel, Subscription
  Webhooks and Subscription Find from five immutable website snapshots. All five
  initial independent content reviews approved; initial worker handoffs passed
  4/5. Subscription Find required one format-only retry (`completed` changed to
  `candidate_ready`); source, quotes and concept suggestions remained unchanged.
- Five full initial reviews, no full-analysis retries, no targeted rereviews and
  no coordinator semantic repairs. Two existing concepts received reciprocal
  retrieval routes; no new concepts or copied API specifications.
- Preserved update/default/verification distinctions, cancellation scope,
  event-specific trigger and payload qualifications, lookup code evidence and
  result-limitation notices without interpreting unread legal text.
- Company/index cover 46 cumulative sources: thirty website plus sixteen GitHub
  summaries, excluding changelogs. Final audit and timing records:
  `tracking/ingest/braintree/braintree-campaign-06/`.
  Query audit: 10/10 PASS, no extra selected raw reads or post-audit repairs;
  operational closure: 19m20s. Mechanical close and nine typed-page checks passed.
  No collection, GitHub ingest, commit, push or following campaign executed.

## [2026-09-20] ingest | Braintree website C05

- Ingested five independently read and reviewed Node website snapshots: Customer
  Create, Payment Method Find, Payment Method Webhooks, Customer Delete and
  Customer Find. Five initial approvals, zero retries or coordinator semantic
  repairs; two existing concepts received approved reciprocal routes.
- Preserved incomplete prose and missing invocation evidence without guessed
  code, policy notices without unread legal interpretation, scoped PayPal/Venmo
  events and cascading deletion effects. Raw files remain unchanged.
- Company/index now cover 41 cumulative sources: twenty-five website plus sixteen
  GitHub summaries, excluding changelogs. Initial native thread-limit dispatch
  was reconciled by reusing an idle Sol medium worker with the same trusted order.
- Final audit: 10/10 PASS, zero extra full raw reads or repairs. Operational
  closure: 15m35s. Audit/timings: `tracking/ingest/braintree/braintree-campaign-05/`.
  No collection retry, GitHub ingest, commit, push or following campaign executed.

## [2026-09-20] ingest | Braintree website C04

- Ingested five independently read and reviewed website snapshots: JavaScript v3
  Tokenization Keys, Node Webhook Testing, Node Nonce Find, Node Nonce Create, and
  Node Payment Method Delete. Initial approvals: 4/5; five full initial reviews
  and one targeted rereview, with no full retry or coordinator semantic repair.
- The bounded correction preserved Braintree's should-only guidance in a concept
  route instead of presenting it as an enforced restriction. Source and quotes
  were unchanged. Three existing concepts received reciprocal retrieval routes;
  no new concepts or copied API specifications.
- Preserved reduced privileges, test-versus-production boundaries, non-consuming
  lookup, source-qualified creation guidance and destructive deletion consequences.
  Company/index cover 36 cumulative sources: twenty website plus sixteen GitHub
  summaries, excluding changelogs. Raw evidence remains unchanged.
- Final audit: 10/10 PASS, no extra full raw reads or repairs. Operational closure:
  17m01s. Audit and timings: `tracking/ingest/braintree/braintree-campaign-04/`.
  No collection, GitHub ingest, commit, push or following campaign executed.

## [2026-09-19] ingest | Braintree website C03

- Ingested five independently read and reviewed snapshots: Node Submit for
  Settlement, Authorization Overview, Node Client Token Generate, Node Transaction
  Void, and Client Token Guide. All five approved on their first attempt;
  five full initial reviews and zero worker retries. Final query audit found a
  narrower PayPal void qualification in related authorities, triggering one
  bounded post-audit warning/evidence correction with independent review.
- Final fixed questions: 10/10 PASS; one independently approved post-audit repair
  preserves the narrower PayPal qualification and two fully read supplemental
  evidence routes. Operational closure took 22m39s; no speedup over C02 claimed.
- Added approved retrieval routes to two existing concepts, with no new concepts
  or duplicated API specifications. Preserved client-versus-payment authorization,
  customer scope, PayPal-specific void eligibility, conditional reversal and
  settlement availability qualifications. Raw evidence is unchanged.
- Company and provider index cover 31 cumulative sources: fifteen website and
  sixteen GitHub summaries, excluding changelogs. Final query audit and close
  checks are recorded in `tracking/ingest/braintree/braintree-campaign-03/`.
- No collection retry, GitHub ingest, commit or push performed by this campaign.

## [2026-09-19] ingest | Braintree website C02

- Ingested five independently read and reviewed snapshots: JavaScript v3 Hosted
  Fields Events, Node Transaction Refund, Node Webhook Parse, Payment Method
  Nonces, and Node Webhook Create. Raw evidence remains unchanged.
- First-pass approvals: 4/5. One bounded correction distinguished the signature
  parameter from the signed payload and strengthened quote coverage. Five initial
  full reviews and one targeted rereview; zero full retries or coordinator
  semantic repairs.
- Updated three existing concepts with approved routes and scoped webhook
  semantics; no new concepts. Company and provider index now cover 26 cumulative
  sources: ten website and sixteen GitHub summaries, excluding changelogs.
- Final retrieval audit: 10/10 passed, no extra raw reads or query repairs.
  Evidence and per-stage timing: `tracking/ingest/braintree/braintree-campaign-02/`.
- No collection retry, GitHub ingest, commit or push performed by this campaign.

## [2026-09-19] ingest | Braintree website C01

- Ingested five separately read and independently reviewed website snapshots:
  Get Started, Node Transaction Sale, Webhooks Overview, Control Panel Overview,
  and JavaScript v3 client-side credit-card support. Website documentation remains
  distinct from the sixteen cumulative GitHub repository sources.
- First-pass approvals: 2/5. Three bounded corrections addressed risk/fraud
  prerequisites, ACH Direct Debit event scope, and Dashboard/email-receipt wording.
  Five completed initial full reviews and three targeted rereviews; no full retry.
  One interrupted cards review had no receipt and was restarted on resume.
- Added two provider concepts (Webhooks and Control Panel), updated three existing
  concept routes/boundaries, and preserved source-qualified Drop-in lifecycle and
  Transaction Sale example inconsistencies. Source count is 21, excluding separate
  GitHub changelog pages.
- Final retrieval audit: 10/10 questions passed, no extra raw reads or query repairs.
  Raw evidence is unchanged; detailed checks and the interruption-aware timing
  record live in `tracking/ingest/braintree/braintree-campaign-01/`.
- No collection retry, GitHub ingest, commit or push was performed by this campaign.

## [2026-09-16] ingest | braintree-web 3.145.0

- Delta-ingested work item `github-16166784785e0ab99eae` at `732ed094354d650605e678d98246ce6332952ad3`, preserving 3.143.0 and 3.144.0 knowledge.
- Fully read all 29 changed retained files and their patches; verified hashes and reconciled all 47 upstream changes. Under the explicit one-item exception, mechanically checked 18 excluded-file dispositions without claiming full semantic review of excluded diffs; 303 retained files were unchanged.
- Updated three existing concepts, cumulative source/changelog, company and index for v6 checkout-with-vault, ECD-gated Venmo desktop address requests/QR rescan, and loading/popup recovery. Gateway output and delegated runtime behavior are not guaranteed by these changes.
- No payment-flow execution claimed. Details: [[source-github-braintree-web]] and [[changelog-github-braintree-web]].

## [2026-08-31] ingest | braintree/uuid `@braintree/uuid@2.0.0`

- Approved and processed work item `github-eb6d76e762d6316a4a73` in full mode at exact SHA `d134a2ca93d12705a76ff036baeba568016f9b13`.
- Read the complete nine-path packet covering the six-file implementation and documentation capsule, release record, empty upstream release notes, and snapshot manifest; the packet had no evidence gaps or unclassified files.
- Established cumulative and package-qualified source pages for the `crypto.randomUUID()` to `crypto.getRandomValues()` fallback chain, explicit v4 and variant bits, and failure when no secure random source is available.
- Preserved the utility boundary: UUID generation does not create payment resources, provide API idempotency, tokenize payment data, establish eligibility, or process a transaction.
- Recorded the `braintree-web@3.144.0` UUID `2.0.0` dependency, the Drop-in `1.47.0` UUID `1.0.1` boundary, missing exact v1 comparison, unavailable release-note body, and MIT-versus-ISC metadata conflict.

## [2026-08-30] ingest | braintree/restricted-input `default-branch@8dcc6ea`

- Approved and processed work item `github-b52bdd6b17240e0c7792` in full mode at exact SHA `8dcc6ea9e6cea44eef2b02fbc3f7569a602fa089`.
- Read the complete current 24-file non-test source capsule, both exact-SHA manifests, comparison and patch, packet, and required Braintree and root context; hashes passed and the packet had no evidence gaps or unclassified changes.
- Established cumulative and commit-qualified source pages plus [[payment-input-formatting]] for patterns, permanent characters, paste and autofill, caret preservation, and browser-specific strategies.
- Preserved the utility boundary: formatting does not detect a card brand, validate or mask a PAN, tokenize a card, establish merchant acceptance, or process a payment.
- Recorded the unreliable Git-tag identity, generated-package exclusion, delegated `@braintree/browser-detection@^2.1.1` behavior, and README conflict between "IE11+" and listed/source-supported legacy IE paths.

## [2026-08-29] ingest | braintree/credit-card-type `credit-card-type@10.3.0`

- Approved and processed work item `github-faa7694d8e76907c4f02` in full mode at exact SHA `fbd8ed80a411fa9b238055208c19a7323cd38e21`.
- Read the complete 17-path evidence packet covering the 14-file non-test TypeScript and documentation capsule, release record, and snapshot manifest; the packet had no evidence gaps or unclassified files.
- Established the cumulative source, package-qualified changelog, and [[card-brand-detection]] concept for partial brand inference, ambiguity resolution, formatting/security-code metadata, and mutable custom-card behavior.
- Preserved the detector boundary: it does not validate a PAN, establish merchant or network acceptance, select a co-badged network, tokenize a card, or process a payment.
- Recorded exact documentation/runtime differences for numeric normalization, unknown `getTypeInfo`, and boxed `String` handling, plus the `braintree-web@3.144.0` dependency boundary at `credit-card-type@10.2.0`.

## [2026-08-27] ingest | braintree/mobile-sdk-tooling `default-branch@a3b0ffe`

- Approved and processed work item `github-c10bd0ceb7090dd5898f` in full mode at exact SHA `a3b0ffe7931cde179f8b0dfdd5162979adf81683`.
- Read the complete seven-path packet containing the workflow, README, snapshot manifest, and required Braintree and root context; the packet had no evidence gaps or unclassified files.
- Established the cumulative source and commit-qualified changelog for GitHub App authentication, scheduled repository scans, CODEOWNER-aware review-state reduction, inner-source routing, and Slack digest delivery.
- Preserved the engineering-operations boundary: the workflow does not prove SDK behavior, release readiness, merchant eligibility, or payment processing.
- Recorded the 100-open-pull-request cap, manual daylight-saving cron maintenance, individual-only CODEOWNER extraction, and Ubuntu/GNU shell assumptions.

## [2026-08-27] ingest | braintree/popup-bridge-android `popup-bridge@5.3.0`

- Approved and processed work item `github-674c25ce833e37536ebc` in full mode at exact SHA `f30654168b997ea1dd95ebc61901582ae00bebb0`.
- Read the complete 44-path evidence packet covering the 41-file retained implementation capsule, release record, and snapshot manifest; the packet had no evidence gaps or unclassified files.
- Added the independent Android source and changelog and extended [[braintree-popup-bridge]] with Browser Switch, deep-link, pending-request, WebViewClient, Venmo detection, analytics, and platform-parity evidence.
- Preserved the transport boundary and recorded conflicts in minimum SDK, lifecycle handling, version status, and obsolete PayPal data-collector APIs.
- Kept Android and iOS release identities independent while making their common WebView checkout role queryable through one concept.

## [2026-08-27] ingest | braintree/popup-bridge-ios `PopupBridge@3.1.0`

- Approved and processed work item `github-5aefbb37c742b17a51ab` in full mode at exact SHA `00256b4b8c58367287fe35a442a33cd7c010a94f`.
- Read the complete 38-path evidence packet covering the 35-file retained implementation capsule, release record, and snapshot manifest; the packet had no evidence gaps or unclassified files.
- Established the cumulative iOS PopupBridge source, package-qualified changelog, and [[braintree-popup-bridge]] concept for `WKWebView`, `ASWebAuthenticationSession`, callback validation, Venmo app switch, PayPal/Braintree web integration, analytics, and lifecycle behavior.
- Preserved the transport boundary: PopupBridge neither enables a payment method nor creates, tokenizes, or processes a payment; the Braintree or PayPal web integration and merchant server remain independently responsible.
- Recorded the stale podspec and PayPal data-collector APIs, the blank privacy declaration versus runtime analytics metadata, and the decoded-but-undispatched `sendMessage` path.

## [2026-08-23] ingest | braintree/braintree_ruby `braintree@4.40.0`

- Approved and processed work item `github-23d59ffe8258788624b8` in full mode at exact SHA `1217992763cc13f33dbd8b6c51ad2ae058ddd2a8`.
- Read the complete 204-path evidence packet covering the 201-file, 503,484-byte retained implementation capsule plus release records; the packet had no evidence gaps or unclassified changes.
- Established the cumulative Ruby server SDK source and package-qualified release ledger for configuration, client tokens, nonces and vaulting, transaction lifecycle and idempotency, PayPal/Venmo, cards and 3DS, subscriptions, webhooks, runtime, and error semantics.
- Isolated exact `4.40.0` scope to PayPal email validation codes, 3DS pass-through network fields, and Address/Dispute path-traversal hardening.
- Preserved a cross-language difference: retained Node and PHP client-token gateways expose `preferredPaymentMethodToken`, while Ruby `4.40.0` does not.

## [2026-08-19] ingest | braintree/braintree_php `braintree_php@6.37.0`

- Approved and processed work item `github-118cf7cd94ffcd51ebd3` in full mode at exact SHA `0f53ece38397c9fed05b94620634a5a23ef8ee48`.
- Read the complete 229-path evidence packet covering the 226-file, 766,423-byte retained implementation capsule plus release records; the packet had no evidence gaps or unclassified changes.
- Established the cumulative PHP server SDK source, package-qualified release ledger, and shared server-SDK concept for client tokens, nonces and vaulting, transaction lifecycle, PayPal/Venmo, subscriptions, webhooks, credentials, errors, and inventory-level secondary API domains.
- Isolated exact `6.37.0` scope to Address and Dispute path-traversal hardening, PayPal email validation codes, and `preferredPaymentMethodToken`; kept PHP evidence independent from the Node.js package history.
- Recorded the PHP-specific webhook boundary that public/private API keys are required for signature verification and an OAuth access token alone is insufficient.

## [2026-08-13] ingest | braintree/braintree-android-drop-in `drop-in@6.17.0`

- Approved and processed work item `github-64aa2131b6b057d2f41c` in full mode at exact SHA `da8a702bb37e3a4567e5ba4dd8cbc2257acc37c7`.
- Read and hash-audited the complete 168-path, 506,105-byte retained packet, including implementation, public API, demo, localization, Gradle metadata, migration guidance, changelog, and presentation resources.
- Established an independent cumulative source and package-qualified changelog for payment selection, nonce handoff, cards, PayPal, Venmo, Google Pay, saved methods, vault management, 3DS, device data, and redirect handling.
- Preserved the critical dependency boundary: `6.17.0` pins Braintree Android `4.50.0` and must not inherit behavior from the independently retained `braintree-android@5.30.0` source.

## [2026-08-13] ingest | braintree/braintree-ios-drop-in `BraintreeDropIn@9.14.0`

- Approved and processed work item `github-92242b9e450d596215e2` in full mode at exact SHA `d951d104ac960188824bda191be2f57c57351a31`.
- Read and hash-audited the complete 203-file retained capsule, including implementation, public API, demos, localization, package metadata, changelog, and generated presentation assets.
- Established an independent cumulative source and package-qualified changelog for payment selection, nonce handoff, cards, PayPal, Venmo, Apple Pay, saved methods, vault management, 3DS, device data, and UIKit customization.
- Preserved the critical dependency boundary: `9.14.0` requires `braintree_ios` 5.27.0 and must not inherit behavior from the independently retained `braintree-ios@7.9.0` source.

## [2026-08-11] ingest | braintree/graphql-api `default-branch@3a89f42`

- Approved and processed work item `github-d36f782cded039bfef90` in full mode at exact SHA `3a89f427466a0a978dbfcfd953913f4e76c3264a`.
- Read and hash-verified the three-file, 598,607-byte capsule containing the complete GraphQL schema, upstream changelog, and README.
- Established an independent cumulative API-contract source and commit-qualified changelog for transactions, client tokens, vaulting, PayPal, Venmo, 3DS, recurring billing, and broader inventory-level domains.
- Kept schema presence separate from merchant enablement and SDK implementation, and updated the Braintree company and provider index without merging this evidence into `braintree_node`.

## [2026-08-09] ingest | braintree/braintree_node `3.39.0`

- Approved and processed work item `github-a3e31c47bd77ac327a7b` in full mode.
- Read and hash-verified all 173 required paths, including the complete 170-file, 365,394-byte exact-SHA capsule at `raw/github/braintree/braintree_node/snapshots/2026-08-09-7a9270a/manifest.json`.
- Established the cumulative Node.js server source and package-qualified release ledger; recorded gateway transport, client tokens, vaulting, transaction lifecycle and idempotency, PayPal/Venmo boundaries, cards and 3DS, subscriptions, webhooks, and error semantics.
- Isolated exact `3.39.0` scope to PayPal email validation codes, 3DS pass-through network fields, and preferred-payment-method client-token support; the upstream release-note body was unavailable.
- Kept disputes, OAuth, onboarding, reporting, disbursement, and facilitator APIs at inventory depth and updated the Braintree company and provider index.

## [2026-08-01] ingest | braintree/braintree_ios `7.9.0`

- Approved and processed work item `github-2968099ae6a7549cd6a9` in full mode.
- Read and hash-verified the complete 285-file, 1,063,508-byte exact-SHA capsule at `raw/github/braintree/braintree_ios/snapshots/2026-08-01-4e987ca/manifest.json` plus its release record and snapshot manifest.
- Established the cumulative iOS source and release ledger; recorded authorization and nonce boundaries, modular payment clients, PayPal checkout/vault/app switch, native Venmo app/browser and vaulting rules, Apple Pay, cards, 3DS, Shopper Insights, UI components, and server responsibilities.
- Isolated exact `7.9.0` scope to the BraintreeUIComponents iOS 16 deployment-target correction and kept broader v7 migration behavior as cumulative baseline context.
- Created the iOS SDK concept and updated Braintree, PayPal/Braintree, recurring-payment, company, and provider-index knowledge without conflating standalone PayPal iOS evidence.

## [2026-08-01] ingest | braintree/braintree_android `5.30.0`

- Approved and processed work item `github-8bf8fabdfdc1687790bd` in full mode.
- Read and hash-verified the complete 388-file, 1,171,992-byte exact-SHA capsule at `raw/github/braintree/braintree_android/snapshots/2026-08-01-51f183a/manifest.json`.
- Established the cumulative Android source and release ledger; recorded native request/launcher/result handling, card and 3DS paths, PayPal checkout and vaulting, separate Venmo app/browser and multi-use vault behavior, Shopper Insights, UI components, and merchant-enablement boundaries.
- Isolated exact `5.30.0` changes: public suspend APIs, Visa Checkout removal and configuration deprecation, Android API 37 build targets, and PayPal/Venmo button sizing.
- Created the Android SDK concept and updated the Braintree company and provider index without merging standalone PayPal Android evidence.

## [2026-07-28] ingest | braintree/braintree-web-drop-in `1.47.0`

- Approved and processed work item `github-88d13a8f0c219387aab4` in full mode.
- Read and hash-verified the complete 86-file, 466,847-byte exact-SHA capsule at `raw/github/braintree/braintree-web-drop-in/snapshots/2026-07-28-ec1c7c5/manifest.json`.
- Established an independent cumulative source and release ledger for the prebuilt UI; recorded payment views, vaulted-method handling, 3DS, fraud data, localization, and sanitization changes.
- Recorded the `braintree-web@3.123.2` dependency boundary and scheduled 2026 deprecation/2027 unsupported milestones; created the Drop-in concept and updated the Braintree company and provider index.

## [2026-07-28] ingest | braintree/braintree-web `3.144.0`

- Approved and processed work item `github-236dd1f1ac8a3f30f537` in full mode.
- Verified the 330-file exact-SHA capsule at `raw/github/braintree/braintree-web/snapshots/2026-07-28-41460fb/manifest.json`: 319 files are byte-identical to `3.143.0`, 10 changed, and one Edit FI story was added.
- Preserved the `3.143.0` baseline while adding PayPal View/Edit Funding Instrument, PayPal Checkout v6 session options, the Venmo incognito-detection fallback, and the `framebus@6.1.0` update.
- Updated the cumulative source, release ledger, Braintree company, two existing concepts, and provider index; no new source or concept page was required.

## [2026-07-28] ingest | braintree/braintree-web `3.143.0`

- Approved and processed work item `github-1ab2662d292502a53058` in full mode.
- Read and hash-verified the complete 329-file, 2,162,444-byte exact-SHA capsule at `raw/github/braintree/braintree-web/snapshots/2026-07-27-bae582d/manifest.json`; 27 stories were retained and five mocks were excluded as tests.
- Established the cumulative source and package-qualified release ledger at exact SHA `bae582d791026c143abb91c3bdcada92b8c060f6`.
- Recorded client/nonce architecture, Hosted Fields, 3D Secure, PayPal Checkout v6, Venmo, wallets, local and bank methods, risk data, Payment Ready, and delegated runtime boundaries.
- Created the Braintree company, concept, and provider index; extended [[paypal-braintree-integration]] with independent Braintree Web evidence.
