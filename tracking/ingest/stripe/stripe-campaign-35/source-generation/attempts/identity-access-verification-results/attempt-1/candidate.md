---
title: "November 2026 accessing Stripe Identity verification results"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/identity/access-verification-results"
raw_files:
  - "stripe-identity-access-verification-results-2026-11-07.md"
tags: [stripe, identity, verification, privacy]
---

## November 2026 accessing Stripe Identity verification results

The November 7, 2026 guide recommends controlled access through the Identity Dashboard where practical and limiting the personal data an integration retrieves. For standard results such as the check status, an ordinary secret key can be sufficient. Expanding a Session's `verified_outputs` or `last_verification_report` includes the fields in that object that are accessible with the ordinary key. Reports are created after all checks for a submitted session have been processed (raw lines 9–51 and 91–100).

The name row in the access table lists `verified_outputs.first_name` and `verified_outputs.last_name` with `last_verification_report` in the expansion column. The Node.js example instead expands `verified_outputs` to read the first name. These are distinct documented examples without an observed request result (raw lines 15–25 and 53–73).

### Restricted credentials and the recent access window

- For sensitive results, the guide uses server-side requests authenticated by a restricted key and explicitly expands the required fields. Examples include date of birth, ID number, document number and document expiration. The Dashboard key uses **Identity Verification Results** and **Recent Detailed Verification Results** with **Read** access. Add **Files Write** if accessing collected images (raw lines 26–36 and 77–127).
- The overview labels the 48-hour window by when verifications were **processed**. The later permission instructions label it by when they were **submitted**. The guide leaves the governing timestamp unresolved (raw lines 33–36 and 197–211).
- For access beyond that window, the guide directs the business to review the need, restrict the key to the production servers' IPv4 addresses or CIDR ranges, save those restrictions and then add **All Detailed Verification Results** (raw lines 197–211).

### Image access and key rotation

Document and face images are File references on the report in `document.files`, `selfie.document` or `selfie.selfie`. The guide requires FileLinks for those images to expire within 30 seconds. It recommends sending the short-lived URL to the client for display, avoiding downloads and copies, and redacting the session and collected images when the purpose is complete. It also asks businesses to describe their sensitive-result use in their privacy policy (raw lines 130–172 and 188–195).

If a restricted key is compromised, the guide says to roll and expire it immediately, check the key's request logs and security history, and contact Stripe Support if sensitive data might have been accessed. Webhook endpoints created with the rolled key remain active (raw lines 174–190).

## Related Pages

- [[stripe]] and [[stripe-index#api/identity|Identity API index]]
- [[source-stripe-api-identity-verification-sessions-object#Status and results|VerificationSession status and results]]
- [[source-stripe-api-identity-verification-reports-object#Report type and check results|VerificationReport check fields]]
- [Stripe API key best practices](https://docs.stripe.com/keys-best-practices.md) and [Identity privacy guidance](https://support.stripe.com/questions/privacy-considerations-for-handling-id-verification-data-as-a-business)

## Raw Sources

- [[raw/stripe-identity-access-verification-results-2026-11-07|November 2026 Identity sensitive result access guide]]
