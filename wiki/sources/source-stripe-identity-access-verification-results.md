---
title: "November 2026 accessing Stripe Identity verification results"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/identity/access-verification-results"
raw_files:
  - "stripe-identity-access-verification-results-2026-12-29.md"
  - "stripe-identity-access-verification-results-2026-11-07.md"
tags: [stripe, identity, verification, privacy]
---

## December 29, 2026 · Access verification results

For server-side processing or internal review, a Stripe Identity integration can download image bytes directly with a restricted key and **Files Read**. For client display, use **Files Write** to create a `FileLink` that expires within 30 seconds and send its URL to the client.

Consider controlled Dashboard access first and limit personal data retrieval. A secret key suffices for `status` without expansion. Stripe creates a `VerificationReport` after processing all checks for a submitted session. For sensitive API results, grant **Identity Verification Results** and **Recent Detailed Verification Results** read access and explicitly expand the required fields. Use a live restricted key in production (lines 11–31, 49–51, 85–86, 93–119).

- Technical access alone does not establish permission to share or retain images. The guide warns that some countries, including Germany, have laws prohibiting sharing ID document images or keeping them longer than necessary (line 138). For direct downloads, use a file ID from `document.files`, `selfie.document` or `selfie.selfie`. Avoid unnecessary copies, restrict access and retain images only as long as necessary. Redact sessions and images after use. Session redaction leaves local copies intact (lines 132–138, 174–188).
- Roll a compromised key and expire it immediately. Review request logs and security history. Webhook endpoints created with the key remain active. Contact Stripe Support if you suspect unauthorized access to sensitive data and describe sensitive result use in your privacy policy (lines 196–206).

> [!warning] Contradiction
> The guide measures the recent 48-hour window from processing in the overview and submission in the permission instructions. It does not resolve which timestamp governs. For longer access, assess the need, restrict the key to production server IPv4 addresses or CIDR ranges, save it and add **All Detailed Verification Results** (lines 35–36, 215–227).

On November 7, 2026, the guide prescribed **Files Write** and a `FileLink` for image access and discouraged server downloads (lines 86, 140–172). On December 29, 2026, it distinguishes client display from direct server downloads with **Files Read** and no `FileLink`. The 30-second maximum for document and selfie links remains. Saving bytes to disk is only a curl example (lines 86, 140–188). Both captures retain the warning about country-specific restrictions on sharing and retaining ID document images (line 138). The December table changes the name expansion from `last_verification_report` to `verified_outputs`, matching the unchanged Node.js example, and replaces `last_verification_report.document.id_number.type` with `last_verification_report.id_number.id_number_type` for ID number type (both captures, lines 19, 23, 53–73).

Evidence — [[raw/stripe-identity-access-verification-results-2026-12-29|Access verification results, December 29]] · December 29, 2026, lines 15–36, 85–86, 93–100, 130–188, 192–206 and 213–227.

Related — [[stripe]] · [[stripe-identity]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-identity-access-verification-results-2026-12-29|December 29, 2026 · Access verification results]]

- [[raw/stripe-identity-access-verification-results-2026-11-07|November 2026 Identity sensitive result access guide]]
