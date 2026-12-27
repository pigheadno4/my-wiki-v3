<!-- Source URL: https://developer.paypal.com/platforms/embedded-integration/merchant-onboarding-flows.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Merchant onboarding flows for embedded integration
description: See how account type and verification status change the onboarding
  steps and webhook events.
---

# Merchant onboarding flows for embedded integration (/platforms/embedded-integration/merchant-onboarding-flows)



Review the onboarding steps and webhook events for existing and new merchants after you integrate the Partner SDK. Merchants follow one of two flows, depending on whether they have an existing PayPal account.

## Existing merchant [#existing-merchant]

Merchants with an existing PayPal business account can link it to create a partner delegated merchant account. Merchants with a verified account can start processing payments immediately.

### Verified account (instant approval) [#verified-account-instant-approval]

PayPal approves these merchants instantly from their verified data, and they can start processing payments immediately.

1. The merchant enters the welcome page and selects **Set up faster and easier**.
2. The merchant logs into their qualified PayPal business account.
3. The merchant reviews and consents to sharing data between their primary business account and the new partner delegated merchant account.
4. PayPal creates a partner delegated merchant account using existing verified data.
5. On successful account creation, PayPal sends:
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-CREATED` with `account_id`
6. On successful verification, PayPal sends:
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-STATUS-CHANGED` to confirm that all payment capabilities are active
7. The merchant accesses the partner co-branded servicing homepage for the new partner delegated merchant account.

### Unverified account [#unverified-account]

Merchants with an existing unverified PayPal business account must complete additional data collection and verification requirements.

1. The merchant enters the welcome page and selects **Set up faster and easier**.
2. The merchant logs into their qualified PayPal business account.
3. The merchant reviews and consents to data sharing between the primary business account and the new partner delegated merchant account.
4. PayPal creates a partner delegated merchant account but requires additional verification.
5. On successful account creation, PayPal sends:
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-CREATED` with `account_id`
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-STATUS-CHANGED` for verification process in progress
6. The merchant completes additional profile information required in their PayPal business account and submits verification documents.
7. When the merchant updates profile data, PayPal sends:
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-UPDATED`
8. PayPal reviews the documents. After approval, PayPal enables payment capabilities and sends:
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-STATUS-CHANGED`
9. The merchant accesses the partner co-branded servicing homepage for their new partner delegated merchant account.

## New merchant [#new-merchant]

Merchants without PayPal accounts can create a business account and a partner delegated merchant account through the embedded experience.

1. The merchant enters the welcome page and selects **Add info on your own**.
2. The merchant creates a primary PayPal business account with the mandatory details.
3. The merchant reviews and consents to data sharing between the primary business account and the partner delegated merchant account.
4. PayPal creates a partner delegated merchant account linked to the primary business account.
5. On successful account creation, PayPal sends:
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-CREATED` with `account_id`
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-STATUS-CHANGED` to indicate that verification is in progress
6. The merchant enters the business information and beneficial owner details.
7. After the merchant submits their profile data, PayPal sends:
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-UPDATED`
8. PayPal attempts instant verification or requests supporting documents. If instant verification fails, PayPal sends:
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-STATUS-CHANGED` to indicate that document upload is required
9. PayPal reviews and approves the verification. After verification completes, PayPal sends:
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-STATUS-CHANGED`. PayPal doesn't send webhooks for rejected documents.
10. The merchant accesses the partner co-branded servicing homepage for their partner delegated merchant account.

> **Info:** **Note:** To track the status of a payment, use either the `account_id` from webhook events or the `tracking_id`. Send `GET` requests with these IDs to check the payment processing status. For more information about setting up and using webhooks, see [Track onboarding status](/platforms/embedded-integration/build-merchant-onboarding-flow/#track-onboarding-status).
