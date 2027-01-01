---
title: "November 2026 explaining Stripe Identity to customers"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/identity/explaining-identity"
raw_files:
  - "stripe-identity-explaining-identity-2026-11-07.md"
tags: [stripe, identity, verification, privacy]
---

## November 2026 explaining Stripe Identity to customers

The November 7, 2026 guide provides customer FAQ copy to adapt to the business's actual verification methods. Its examples cover checking government photo ID authenticity, matching a selfie to the ID, validating identity attributes, and verifying contact information. Some flows can use current contact information without photos or documents. Stripe says it asks for consent before collecting and using biometrics where applicable. For verification using only contact information, the guide says biometric consent does not apply. Stripe describes processing name, phone number, address and email for fraud prevention under its Privacy Policy (raw lines 29 and 82). The guide asks the business to explain what it receives, uses, stores and shares, disclose cookies where applicable, identify Stripe as a service provider and link its own privacy policy (raw lines 9–39 and 55–62).

### Customer preparation, results and data access

For document checks, the checklist asks customers to use a valid, unexpired physical ID and a camera, with clear images and unobstructed faces and documents where required. For contact-only checks, it asks customers to give their current details. Offer customer support for disputed or unsuccessful results. The guide notes that an additional check or a non-biometric alternative might apply, depending on the flow and regional requirements (raw lines 41–62 and 74–83).

The sample data-access answer says the platform and Stripe can access submitted information and Stripe might use trusted verification providers under its privacy policy. The guide limits that stock answer to businesses that do not store additional copies and asks businesses to add their own storage and access-control policy (raw lines 64–72).

### Deletion and opt-out requests

For Identity data Stripe stores as the business's processor, the business evaluates deletion and can use the VerificationSession redaction endpoint. Additional copies kept by the business require separate handling. Stripe says it responds to direct end-user requests for data it holds as an independent controller and also directs the user back to the business for processor-side requests. It provides [Stripe Privacy](mailto:privacy@stripe.com) for contacting Stripe about controller-side requests or opting out of Stripe's use of identity data, including biometrics (raw lines 83–93).

## Related Pages

- [[stripe]] and [[stripe-index#api/identity|Identity API index]]
- [[source-stripe-api-identity-verification-sessions-redact#Overview|VerificationSession redaction operation]]
- [Stripe Privacy Policy](https://stripe.com/privacy) and [business guidance for handling ID verification data](https://support.stripe.com/questions/privacy-considerations-for-handling-id-verification-data-as-a-business)
- [Stripe Identity customer support FAQ](https://support.stripe.com/questions/common-questions-about-stripe-identity) and [media assets](https://stripe.com/newsroom/information)

## Raw Sources

- [[raw/stripe-identity-explaining-identity-2026-11-07|November 2026 customer Identity FAQ and deletion guidance]]
