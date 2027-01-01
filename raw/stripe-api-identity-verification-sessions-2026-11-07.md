<!-- Source URL: https://docs.stripe.com/api/identity/verification_sessions -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Verification Sessions

## Endpoints

### Create a VerificationSession

- [POST /v1/identity/verification_sessions](https://docs.stripe.com/api/identity/verification_sessions/create.md)

### Update a VerificationSession

- [POST /v1/identity/verification_sessions/:id](https://docs.stripe.com/api/identity/verification_sessions/update.md)

### Retrieve a VerificationSession

- [GET /v1/identity/verification_sessions/:id](https://docs.stripe.com/api/identity/verification_sessions/retrieve.md)

### List VerificationSessions

- [GET /v1/identity/verification_sessions](https://docs.stripe.com/api/identity/verification_sessions/list.md)

### Cancel a VerificationSession

- [POST /v1/identity/verification_sessions/:id/cancel](https://docs.stripe.com/api/identity/verification_sessions/cancel.md)

### Redact a VerificationSession

- [POST /v1/identity/verification_sessions/:id/redact](https://docs.stripe.com/api/identity/verification_sessions/redact.md)

## Events

- `identity.verification_session.canceled`
Occurs whenever a VerificationSession is canceled

- `identity.verification_session.created`
Occurs whenever a VerificationSession is created

- `identity.verification_session.processing`
Occurs whenever a VerificationSession transitions to processing

- `identity.verification_session.redacted`
Occurs whenever a VerificationSession is redacted.

- `identity.verification_session.requires_input`
Occurs whenever a VerificationSession transitions to require user input

- `identity.verification_session.verified`
Occurs whenever a VerificationSession transitions to verified

A VerificationSession guides you through the process of collecting and verifying the identities of your users. It contains details about the type of verification, such as what [verification check](https://docs.stripe.com/identity/verification-checks.md) to perform. Only create one VerificationSession for each verification in your system.

A VerificationSession transitions through [multiple statuses](https://docs.stripe.com/identity/how-sessions-work.md) throughout its lifetime as it progresses through the verification flow. The VerificationSession contains the user’s verified data after verification checks are complete.

Related guide: [The Verification Sessions API](https://docs.stripe.com/identity/verification-sessions.md)
