<!-- Source URL: https://developer.paypal.com/platforms/embedded-integration/test-go-live.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Test and go live with embedded integration
description: Simulate verification failures in the sandbox, then switch to live
  endpoints and credentials.
---

# Test and go live with embedded integration (/platforms/embedded-integration/test-go-live)



Validate that your integration handles both successful and unsuccessful onboarding flows before going live. Use the following negative testing scenarios in the PayPal sandbox to confirm that your application responds correctly to verification failures.

## Negative testing scenarios [#negative-testing-scenarios]

When testing your Partner SDK integration, simulate the verification failure scenarios in the following tables using the test values shown.

> **Note:** **Note**: Test values are case sensitive.

### Customer identification program (CIP) verification failure for non-legal entities [#customer-identification-program-cip-verification-failure-for-non-legal-entities]

| Test scenario                                                                                            | Test value                                               | Response code | Verification failure     |
| -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- | ------------- | ------------------------ |
| Individual merchant verification for name, date of birth (DOB), Social Security number (SSN), or address | Use `DECLINED` for Primary Account User (PAU) First Name | 310           | CIP verification failure |

### CIP verification failure for legal entities [#cip-verification-failure-for-legal-entities]

| Test scenario                                                                                                   | Test value                                          | Response code | Verification failure           |
| --------------------------------------------------------------------------------------------------------------- | --------------------------------------------------- | ------------- | ------------------------------ |
| Business entity verification for business party info (business address, identity, business registration number) | Use `DECLINED` for Business Name and PAU First Name | 321/322/323   | CIP failure for legal entities |

### Beneficial owner CIP verification failure [#beneficial-owner-cip-verification-failure]

| Test scenario                                                            | Test value                        | Response code | Verification failure                     |
| ------------------------------------------------------------------------ | --------------------------------- | ------------- | ---------------------------------------- |
| Beneficial owner stakeholder verification for name, DOB, SSN, or address | Use `DECLINED` for PAU First Name | 500/501/502   | Beneficial owner CIP stakeholder failure |

## Go live [#go-live]

Complete the following steps to move your integration from the sandbox to the live environment.

### Switch from sandbox to live API endpoints [#switch-from-sandbox-to-live-api-endpoints]

Update the following URLs in your integration:

* Change the SDK URL from `https://www.paypalobjects.com/sdk/v1/js/sandbox.partner.js` to `https://www.paypalobjects.com/sdk/v1/js/partner.js`
* Update the API base URL from `https://api-m.sandbox.paypal.com` to `https://api-m.paypal.com`

### Replace sandbox credentials with live credentials [#replace-sandbox-credentials-with-live-credentials]

Complete the following:

* Use your live client ID and client secret.
* Make sure your live PayPal Business account is approved for embedded integration.

### Deploy and test your live integration [#deploy-and-test-your-live-integration]

Confirm that everything works correctly.
