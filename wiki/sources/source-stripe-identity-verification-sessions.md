---
title: "November 2026 Identity VerificationSession lifecycle"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/identity/verification-sessions"
raw_files:
  - "stripe-identity-verification-sessions-2026-12-29.md"
  - "stripe-identity-verification-sessions-2026-11-07.md"
tags: [stripe, identity, verification-sessions, webhooks]
---

## December 29, 2026 · The Verification Sessions API

Redacting a Stripe Identity `VerificationSession` in `requires_input` automatically cancels it and sends only `identity.verification_session.redacted`. Redaction can take up to 7 days.

- Wait for `processing` to finish before requesting redaction through the Dashboard or API. Track `redaction.status` or explicitly subscribe a webhook endpoint to `identity.verification_session.redacted`. All-events subscriptions exclude it.
- Stripe deletes personal information, removes session metadata and redacts associated reports, events and request logs. Redacted sessions remain retrievable with placeholders and cannot be updated. Deleted file contents can no longer be downloaded.

November 7, 2026 documented up to 4 days for redaction, named `requires_action` for automatic cancellation and associated the `.canceled` event with both cancellation and redaction (lines 161, 205, 233). December 29, 2026 documents up to 7 days, identifies `requires_input` and clarifies that redacting a session in that state sends only `.redacted` despite the transition to `canceled` (lines 161, 205, 233). Both captures require waiting for processing to finish and explicitly subscribing to `.redacted` (lines 205, 234).

Evidence — [[raw/stripe-identity-verification-sessions-2026-12-29|The Verification Sessions API, December 29]] · Redacting a VerificationSession, lines 154–163 and 203–205. Session events, lines 229–234.

Related — [[stripe]] · [[stripe-identity]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Identity VerificationSession lifecycle

### Create, present and retry a session

The November 7, 2026 guide walks through document and ID-number checks. Save the VerificationSession ID and try to reuse it if the user resumes an interrupted verification. The guide recommends a creation idempotency key, typically based on an application reference, to avoid duplicates. Retrieve the session-specific `client_secret` on the server and expose it only to the intended user over TLS. Keep the secret out of logs and URLs (raw lines 5–78).

Submission and processing update the status and create a VerificationReport. The guide says this usually takes a few minutes. When all checks pass, the session becomes `verified` and you can expand `verified_outputs`. If a check fails, the guide describes `requires_input`, with `last_error.code` for application handling and `last_error.reason` for a user-facing description. Retrieve the same VerificationSession for a fresh URL or client secret before retrying (raw lines 80–141).

### Cancel and redact

Cancellation permanently disables further submissions and sets `status=canceled`. The guide says to cancel before `processing` or `verified`. The separate [[source-stripe-api-identity-verification-sessions-cancel#Overview|Cancel API reference]] specifically describes cancellation from `requires_input` (primary raw lines 143–150 and [[raw/stripe-api-identity-verification-sessions-cancel-2026-11-07|Cancel API capture]] raw lines 5–9).

Redact a session from the Dashboard or API. Wait if the session is processing. The guide says redaction can take up to four days and tracks completion in the separate `redaction.status` field. A redacted session remains retrievable with placeholders where personal values were removed and can no longer be updated. Redaction removes Session metadata, redacts associated VerificationReports, Events and Request Logs, and prevents File downloads once the contents have been deleted. Before redaction, metadata can associate internal application references with the Session. It is visible in Dashboard and common reports and is excluded from customer display and check decisions. The guide recommends keeping sensitive information such as PII and ID numbers out of Session metadata (raw lines 152–221).

The guide names `requires_action` for automatic cancellation on redaction. The REST Session Object lists `requires_input`, `processing`, `verified` and `canceled`, leaving that wording unresolved (primary raw line 205 and [[raw/stripe-api-identity-verification-sessions-object-2026-11-07|Session Object capture]] raw lines 78–91). The guide's redacted example shows `status=verified` and `redaction.status=redacted` together. It illustrates some placeholder values and leaves the exact shape of other redacted responses open (raw lines 161–201).

### Session events

The table lists the `identity.verification_session` events ending in `.created`, `.processing`, `.verified`, `.requires_input`, `.canceled` and `.redacted`. It associates `.canceled` with cancel or redact, while the fixture shown above keeps a verified Session status after redaction. The guide requires an explicit webhook subscription to the exact `.redacted` event. An all-events endpoint does not include it (raw lines 171–181 and 223–238).

## Related Pages

- [[stripe]] and [[stripe-index#api/identity|Identity API index]]
- [[source-stripe-api-identity-verification-sessions-object#Status and results|VerificationSession status and results]]
- [[source-stripe-api-identity-verification-sessions-retrieve#Overview|Retrieve fresh Session credentials]]
- [[source-stripe-api-identity-verification-sessions-redact#Eligibility and completion|Redaction eligibility and completion]]
- [[source-stripe-identity-access-verification-results#November 2026 accessing Stripe Identity verification results|Sensitive verification results]] and [[source-stripe-identity-handle-verification-outcomes#Verification events and result handling|Webhook outcome handling]]
- [Verify identity documents](https://docs.stripe.com/identity/verify-identity-documents.md)

## Raw Sources

- [[raw/stripe-identity-verification-sessions-2026-12-29|December 29, 2026 · The Verification Sessions API]]

- [[raw/stripe-identity-verification-sessions-2026-11-07|November 2026 Stripe VerificationSession lifecycle guide]]
