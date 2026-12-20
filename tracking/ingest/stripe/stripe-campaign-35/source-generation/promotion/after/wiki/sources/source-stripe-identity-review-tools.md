---
title: "November 2026 Stripe Identity review tools"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/identity/review-tools"
raw_files:
  - "stripe-identity-review-tools-2026-11-07.md"
tags: [stripe, identity, verification, review]
---

## November 2026 Stripe Identity review tools

The November 7, 2026 guide uses Dashboard review to supplement automated verification. List view shows overall status, document country, extracted name and check states. Detailed view adds collected images and the available Insights. A reviewer can override the verification status, prompting a webhook with the new status. The guide leaves the event type open. When Stripe detects a duplicate selfie against completed verifications, the Dashboard shows the matching sessions and the number found in each (raw lines 7–42).

### Blocklist and redaction

- A document entry matches the document type, number and country together. A selfie entry matches facial mapping. A match automatically marks the verification “unverified” in the guide's Dashboard wording pending manual review. Override incorrect results in the Dashboard. See the separate REST [[source-stripe-api-identity-verification-sessions-object#Status and results|Session status reference]] for API values (raw lines 44–53).
- Add an entry from the session's overflow menu. Disabling an entry stops its automatic effect. To restore the behavior, create a new entry from the session containing the same data. A disabled entry cannot be re-enabled. Redacting a session deletes the blocklist entries created from that session (raw lines 55–65).

### Live analytics and submitted attempts

The Analytics tab uses live sessions and excludes test sessions. Created verifications include unfinished, canceled and redacted sessions. Completion rate is submitted verifications divided by started verifications. Verification rate is successfully verified divided by submitted. The guide describes submitted verifications as completed and submitted, and says each submitted verification is charged regardless of outcome. Each attempt generates a new VerificationReport. The created report metric counts attempts that were completed and submitted, and the successful report metric counts attempts that verified successfully after submission (raw lines 67–85).

The separate [[source-stripe-identity-before-going-live#Production safeguards and support|November 2026 production checklist]] describes usage-based charges per completed verification (before-going-live raw line 20). These are the two guides' dated billing descriptions.

The guide also recommends workflows for changes after a status override and support for users who request a non-biometric method (raw lines 87–113).

## Related Pages

- [[stripe]] and [[stripe-index#api/identity|Identity API index]]
- [[source-stripe-api-identity-verification-sessions-object#Status and results|Session states and results]]
- [[source-stripe-api-identity-verification-sessions-redact#Overview|Session redaction operation]]
- [[source-stripe-api-identity-verification-reports#Report creation, retrieval and images|VerificationReport creation and retrieval]]
- [[source-stripe-identity-insights#November 2026 Stripe Identity insights|Dashboard Insights]] and [[source-stripe-identity-handle-verification-outcomes#Verification events and result handling|Identity outcome events]]

## Raw Sources

- [[raw/stripe-identity-review-tools-2026-11-07|November 2026 Stripe Identity review tools guide]]
