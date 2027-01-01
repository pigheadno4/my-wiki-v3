---
title: "Adyen Docs: Standalone authentication"
type: source
date_ingested: 2026-10-10
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/3d-secure/standalone-authentication"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/3d-secure/standalone-authentication/2026-12-27.md"
  - "adyen/docs/online-payments/3d-secure/standalone-authentication/2026-09-15.md"
tags: [adyen, 3d-secure, 3ds2, authentication, advanced-flow]
---

## Overview

Adyen’s December 27, 2026 guide separates standalone 3DS2 shopper authentication from later payment authorization with Adyen or another PSP. It requires Advanced flow, Native or Redirect 3DS2, an API key with the Checkout webservice role and Standard webhooks with AUTHENTICATION enabled. Neither /sessions nor Hosted Checkout can trigger it (lines 19–33).

## Key takeaways

Enable both 3DS response settings and configure a Dynamic 3D Secure trigger or set authenticationData.attemptAuthentication to always. Set authenticationData.authenticationOnly to true in POST /payments and when submitting authentication results to /payments/details (lines 35–43, 63–83, 960–964).

For another authorizing PSP or acquirer, Adyen recommends matching acquirer enrollment data in the authentication request because mismatches can cause refusals. The acquirer table requires threeDSRequestorID and threeDSRequestorName for Visa and Mastercard (lines 89–92, 894–909).

Follow the challenge, fingerprint or redirect action. AuthenticationNotRequired permits standard payment processing. AuthenticationFinished signals completion. Check threeDS2Result.transStatus for Y indicating success, or additionalData.threeDAuthenticatedResponse for redirects (lines 880–890, 1340–1348).

For separate Adyen authorization, preserve the authenticating co-badged brand and applicable returned Cartes Bancaires fields. Map authenticationValue to mpiData.cavv for all schemes. The curl example includes it, but Java and JavaScript omit it without establishing optionality. Authorised confirms authorization (lines 1483–1503, 1521–1530, 1587–1594, 1811–1819, 2069).

After failed authorization, retry with another PSP using the same unexpired data only if the initial refusalReasonRaw was outside 04, 07, 12, 14, 15, 41, 43, 46, 57, R0, R1 and R3. Cryptogram validity is 45 days for Amex, 90 for CUP and Visa, and 95 for Mastercard (lines 1462–1481, 2081–2090).

> [!warning] Contradiction
> Conflict. On 2026-09-15, lines 1055–1062 prohibited reusing authentication data across PSPs even after failed authorization. On 2026-12-27, lines 1456–1481 permit the merchant to retry failed authorization with another PSP using the same unexpired data unless the initial refusalReasonRaw was 04, 07, 12, 14, 15, 41, 43, 46, 57, R0, R1 or R3. The earlier blanket prohibition no longer describes the December guidance. Scheme-specific expiry periods remain unchanged (2026-09-15 lines 1140–1149 and 2026-12-27 lines 2081–2090). Both captures recommend matching acquirer enrollment data to reduce refusals and identify the Visa and Mastercard requestor fields as required in the acquirer table (2026-09-15 lines 87–90, 658–673 and 2026-12-27 lines 89–92, 894–909). December separates latest and earlier library examples for authentication and details requests and adds language-specific authorization examples (2026-09-15 lines 92–642, 731–937, 1086–1126 and 2026-12-27 lines 94–878, 967–1338, 1505–2067). Both mapping tables direct merchants to send authenticationValue as mpiData.cavv for all schemes (2026-09-15 line 1076 and 2026-12-27 line 1495). December’s curl example includes it, while Java and JavaScript omit it (lines 1521–1530, 1587–1594, 1811–1819). Those omissions establish neither optionality nor runtime acceptance. The captures do not establish an operational effective date or a new API minimum.

## Related

- [[adyen]] · [[adyen-3d-secure]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide explains standalone 3D Secure 2 authentication: authenticate a shopper separately from payment authorization, receive authentication data, and later use that data to seek authorization from Adyen or another PSP. The documented route uses Adyen's Advanced flow and does not support triggering standalone authentication through `/sessions` or Hosted Checkout.

The snapshot documents authentication and later authorization as separate operations. It does not prove current merchant eligibility, account configuration, issuer outcome, authorization success, or settlement.

### Key takeaways · 2026-09-15

- The merchant sends `/payments` with `authenticationData.authenticationOnly` set to `true`, handles the returned 3DS2 action through the existing native or redirect integration, and submits the authentication result through `/payments/details` with `authenticationOnly: true`.
- A completed authentication returns `AuthenticationFinished`; `threeDS2Result.transStatus` value `Y` indicates successful authentication. Redirect results are instead documented under `additionalData.threeDAuthenticatedResponse`. See **Perform the authentication** and **Get the 3D Secure 2 authentication data**.
- The setup requires an Advanced-flow online-payments integration, an API credential with the Checkout webservice role, Standard webhooks with the non-default `AUTHENTICATION` event enabled, 3DS2 Native or Redirect setup, and response/configuration settings that cause authentication to be attempted. See **Requirements** for the exact conditions.
- When authentication is performed with Adyen but authorization will use a different PSP or acquirer, the guide recommends providing the matching acquirer enrollment data because mismatches can cause refusals. See **Provide additional acquirer-related data**.
- Authentication data cannot be reused across PSPs and cannot be used after expiry. The snapshot lists different cryptogram-validity periods by scheme; consult **Authentication data expiry** rather than assuming one universal lifetime.
- `AuthenticationNotRequired` means the transaction does not require 3DS authentication and can proceed to a standard payment flow with Adyen or another PSP. The guide lists possible reasons under **Authentication not required reasons**.

### Material qualifications · 2026-09-15

- Standalone authentication is not available through `/sessions` or Hosted Checkout in this guide.
- Authentication success is not payment authorization. A later authorization request is still required, and its outcome is separate.
- Authentication data is time-limited and cannot be retried with a different PSP after it has been sent to one PSP and that authorization fails.
- Field availability varies by scheme; Cartes Bancaires has additional conditional fields, and redirect authentication exposes its result through a different response field.
- This is a documentation snapshot collected on 2026-09-15, not proof of current enablement, supported schemes, or a successful live transaction.

### Detail locators · 2026-09-15

- **Requirements** — Advanced-flow, credential role, webhook, unsupported `/sessions`/Hosted Checkout routes, 3DS2 setup, response-field enablement, and authentication-trigger configuration.
- **Make a payment request for authentication** — request fields by channel, web and mobile qualifications, result-code branching, and language-specific examples.
- **Provide additional acquirer-related data** — cross-PSP/acquirer enrollment data and mismatch warning.
- **Perform the authentication** — action handling, `/payments/details` submission, completion/refusal results, and redirect result location.
- **Get the 3D Secure 2 authentication data** — scheme-qualified `threeDS2Result` fields and `transStatusReason` values.
- **Authorize the payment** — non-reuse warning, Adyen `mpiData` mapping, co-badged-card brand handling, and Cartes Bancaires conditions.
- **Authentication data expiry** — scheme-specific cryptogram validity table.
- **Authentication not required reasons** — `AuthenticationNotRequired` handling and reason values.
- **Testing** — test-guide route and `AUTHENTICATION` webhook outcome notice.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-3d-secure]]
- [[adyen-3ds2-android-sdk]]
- [[adyen-3ds2-ios-sdk]]

## Raw Sources

- [[raw/adyen/docs/online-payments/3d-secure/standalone-authentication/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/3d-secure/standalone-authentication/2026-09-15|Adyen Docs — Standalone authentication (2026-09-15)]]
