---
title: "November 2026 Stripe Identity production checklist"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/identity/before-going-live"
raw_files:
  - "stripe-identity-before-going-live-2026-11-07.md"
tags: [stripe, identity, verification, production]
---

## Production safeguards and support

The November 7, 2026 checklist directs businesses to confirm their use case and business location are supported, review the Identity terms, configure the verification branding, and understand usage-based charges per completed verification. The checklist stores check marks in the browser cache (raw lines 5–20).

- [[source-stripe-identity-review-tools#Live analytics and submitted attempts]] — The separate live Review Tools guide uses completed-and-submitted analytics language and describes charges per submission regardless of outcome. The archived wording leaves the precise billing trigger unresolved.

Stripe recommends limiting each user's attempts, authenticating the user before presenting or redirecting to Identity, and storing only references where possible. Retrieve the VerificationSession when sensitive details are needed. The guide recommends an alternative verification path and an updated customer support process for cases such as declined biometric consent, unsupported documents or unavailable checks. It notes that some jurisdictions might require a non-biometric alternative (raw lines 22–35).

## Verification link expiry and testing

Web redirect session URLs and verification links created in the Dashboard are single-use and expire 48 hours after creation. The checklist says to refresh the link by retrieving the VerificationSession or choosing **Copy link** on its Dashboard details page. The 48-hour rule here concerns those links. See the separate modal credential in [[source-stripe-api-identity-verification-sessions-object#Client credentials|VerificationSession client credentials]] (raw lines 31–32).

If the integration depends on webhooks, test [Identity event handling](https://docs.stripe.com/identity/handle-verification-outcomes.md#test) and follow the [webhook best practices](https://docs.stripe.com/webhooks.md#best-practices). The checklist also points to the general [development checklist](https://docs.stripe.com/get-started/checklist/go-live.md) and [live webhook registration](https://docs.stripe.com/webhooks.md#register-webhook) (raw lines 37–41 and 59–63).

## Privacy disclosures and deletion requests

Explain use and reuse of collected identity data and its disclosure to Stripe in the business's privacy policy. Add the policy URL in Stripe account settings so Identity links to it, and provide customer-facing answers to common verification questions. The guide provides sample disclosure and deletion wording (raw lines 43–57).

For a user's deletion request, the checklist directs the business to redact the VerificationSession and separately tell the user to contact [Stripe Support](https://support.stripe.com) to remove data from Stripe's servers. The guide shows those steps without evidence of a completed deletion (raw lines 54–57).

## Related Pages

- [[stripe]] and [[stripe-index#api/identity|Identity API index]]
- [[source-stripe-api-identity-verification-sessions-object#Client credentials|Modal and hosted-link credentials]]
- [[source-stripe-api-identity-verification-sessions-retrieve#Overview|Retrieve a VerificationSession]]
- [[source-stripe-api-identity-verification-sessions-redact#Eligibility and completion|VerificationSession redaction eligibility and completion]]
- [Supported Identity use cases](https://docs.stripe.com/identity/use-cases.md), [Identity terms](https://stripe.com/identity/legal) and [Identity billing details](https://support.stripe.com/questions/billing-for-stripe-identity)

## Raw Sources

- [[raw/stripe-identity-before-going-live-2026-11-07|November 2026 Identity before-going-live checklist]]
