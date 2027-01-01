<!-- Source URL: https://developer.paypal.com/expanded/best-practices.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: PayPal Expanded Checkout best practices
description: This page describes how to design and operate card payments with
  PayPal Expanded Checkout for strong authorization, effective risk controls,
  and compliant stored-credential handling.
---

# PayPal Expanded Checkout best practices (/expanded/best-practices)



This page explains the best practices and core concepts that drive authorization, risk, and liability for card payments in Expanded Checkout.

It is written for payments and backend engineers who are familiar with card-not-present processing, issuers and acquirers, and REST APIs. It focuses on elements that shape system behavior, such as data quality, 3D Secure, stored credentials, retry patterns, and related signals. It does not include step-by-step integration flows or SDK usage.

## Why data quality drives Expanded Checkout authorization [#why-data-quality-drives-expanded-checkout-authorization]

Passing complete and accurate cardholder data is the most impactful step a partner or merchant can take to improve authorization rates. Card issuers use this data to make real-time approval decisions. Incomplete data increases false declines.

### Important data fields [#important-data-fields]

The Expanded Checkout authorization model assumes the issuer receives a complete cardholder profile. The fields below are the minimum set required for the issuer to evaluate risk correctly.

| Data field                    | API location                                              |
| :---------------------------- | :-------------------------------------------------------- |
| Cardholder name               | `payment_source.card.name`                                |
| Billing address – street      | `payment_source.card.billing_address.address_line_1`      |
| Billing address – city        | `payment_source.card.billing_address.admin_area_2`        |
| Billing address – postal code | `payment_source.card.billing_address.postal_code`         |
| Expiration date               | `payment_source.card.expiry`                              |
| CVV/Security code             | `payment_source.card.security_code`                       |
| Customer first name           | `payment_source.card.attributes.customer.name.given_name` |
| Customer last name            | `payment_source.card.attributes.customer.name.surname`    |

CVV appears in the **Important data fields** table. Sending it impacts approval outcomes in the following cases.

> **Info:** Important: Include CVV in the request when any of the following applies:
>
> Your business processes a higher volume of fraud or carding attempts than typical for your industry.
>
> Issuers in your transaction mix decline authorizations that arrive without a CVV.
>
> The transaction is a customer-initiated transaction (CIT). CVV isn't required for merchant-initiated transactions (MIT), since the customer isn't present to provide it.

For CITs outside these cases, PayPal recommends sending CVV on every transaction. The CVV is one of the strongest signals issuers use to approve card-not-present payments.

### Recommended data fields [#recommended-data-fields]

The following fields are not required but improve risk scoring and authorization outcomes:

| Data field       | API location                                                    | Notes                        |
| :--------------- | :-------------------------------------------------------------- | :--------------------------- |
| Email address    | `payment_source.card.attributes.customer.email_address`         |                              |
| Phone number     | `payment_source.card.attributes.customer.phone.phone_number`    | Mobile preferred             |
| IP address       | `purchase_units[n].supplementary_data.risk.customer.ip_address` | Critical for fraud detection |
| Shipping address | `purchase_units[n].shipping.address`                            | Reduces risk signals         |

### Address Verification Service (AVS) [#address-verification-service-avs]

AVS compares the billing address provided by the customer with the address on file at the card issuer. A complete billing address is a prerequisite for AVS to act as a reliable fraud signal. Issuers use AVS as one of the primary indicators to distinguish legitimate mismatches from fraud. In Expanded Checkout, feed AVS codes into your decisioning model as nuanced signals rather than a pass or fail switch.

> **Info:** **Best Practice:** For non-matching AVS responses, prompt the customer to
> re-verify their billing address before declining the transaction.

| AVS code | Meaning                      | Recommended action                |
| :------- | :--------------------------- | :-------------------------------- |
| `Y`      | Street and ZIP match         | Proceed                           |
| `A`      | Street matches, ZIP does not | Proceed with caution              |
| `Z`      | ZIP matches, street does not | Proceed with caution              |
| `N`      | Neither matches              | Prompt customer to verify address |
| `U`      | Unavailable                  | Proceed (not merchant fault)      |

> **Info:** Issuers outside the US, Canada, and the UK do not consistently support
> AVS.
>
> If you use AVS filters in your fraud-prevention systems, collect the
> billing street and postal code so AVS can be evaluated when available.

## 3D Secure in Expanded Checkout authorization [#3d-secure-in-expanded-checkout-authorization]

3D Secure is an authentication protocol that adds a verification layer for card-not-present transactions. Correct implementation is critical for liability shift protection, regulatory compliance (EU PSD2/SCA), and fraud reduction.

For more information, see:

* [3D Secure Integration](/expanded/3d-secure/)
* [3D Secure Response Parameters](/v5/expanded/3d-secure/response-parameters)

### When Expanded Checkout relies on 3D Secure [#when-expanded-checkout-relies-on-3d-secure]

Think of 3D Secure as a policy switch. You trade a small amount of friction for a significant liability and fraud-reduction benefit in certain scenarios.

* **Mandatory:** EU/EEA transactions (PSD2 Strong Customer Authentication requirement)
* **Recommended:** High-risk verticals (travel, digital goods, subscriptions)
* **Recommended:** High-value transactions (typically >$100)
* **Recommended:** Cross-border transactions

### How 3D Secure changes liability in Expanded Checkout [#how-3d-secure-changes-liability-in-expanded-checkout]

Always check `liability_shift` first when handling a 3D Secure response.

In Expanded Checkout, `liability_shift` is the primary conceptual signal: it tells you whether the issuer or the merchant is expected to absorb fraud losses for this transaction class. Your risk policies should key off this value, not just the presence of 3D Secure.

See [3D Secure Response Parameters](/v5/expanded/3d-secure/response-parameters) for more information.

### Maximizing frictionless authentication [#maximizing-frictionless-authentication]

Frictionless authentication (no customer challenge) provides the best conversion outcome. Increasing the frictionless rate may lead to higher authorization and completion rates because fewer customers drop out during additional challenges.

To maximize frictionless flow, send the following data in your 3D Secure request:

* Billing and shipping address
* Customer email and phone
* IP address
* Account age and purchase history indicators

## Stored credentials and card-on-file [#stored-credentials-and-card-on-file]

Stored credentials (card-on-file) extend a one-time card payment into an ongoing, reusable payment relationship. The way you represent customer-initiated transactions (CIT) and merchant-initiated transactions (MIT) in Expanded Checkout affects authorization rates and customer experience.

Merchant-initiated authorization can improve significantly when CIT and MIT flags are set correctly and you pass the appropriate network transaction references.

See [SCA payment indicators](/platforms/checkout/advanced/customize/sca-payment-indicators) for more information on Strong Customer Authentication.

### Customer-Initiated Transactions (CIT) [#customer-initiated-transactions-cit]

A CIT occurs when the customer is actively participating in the checkout, such as one-click checkout with a saved card. In most Expanded Checkout integrations, the customer completes 3D Secure authentication on the first transaction before storing credentials for future use. Initial authentication improves MIT authorization and shifts liability away from the merchant.

* Authenticate the first CIT with 3D Secure when storing credentials for future use.
* Set `stored_credential.payment_initiator = CUSTOMER`.
* Set `stored_credential.payment_type = ONE_TIME` or `RECURRING`.
* Store the `network_transaction_reference` returned from the first CIT response. You need this value for all future MITs.

### Merchant-Initiated Transactions (MIT) [#merchant-initiated-transactions-mit]

A MIT is an automated charge without active customer participation, such as a subscription renewal or auto-top-up. Successful MIT behavior depends on carrying forward a trusted reference to the original CIT.

* Include `previous_transaction_reference` from the original CIT. Missing references reduce MIT authorization rates.
* Set `stored_credential.payment_initiator = MERCHANT`.
* Set `stored_credential.usage = SUBSEQUENT`.
* Set `stored_credential.payment_type = RECURRING` or `UNSCHEDULED`.

### Network transaction reference priority [#network-transaction-reference-priority]

In Expanded Checkout, network transaction references carry the history of a cardholder's prior approvals. Use the strongest available reference to improve MIT authorization rates.

1. **First Priority:** `previous_transaction_reference` (from PayPal CIT)
   * PayPal manages CIT reference retrieval automatically
   * Highest authorization rates

2. **Second Priority:** `previous_network_transaction_reference` (from a non-PayPal PSP)
   * Use when the initial CIT was processed outside of PayPal
   * Include all relevant network data fields

## Response code handling [#response-code-handling]

Expanded Checkout exposes issuer and system response codes as signals, not just errors. Proper response code handling determines when to retry, when to switch payment methods, and when to stop the flow. It also shapes how you communicate with customers and protects your overall authorization rates.

### Soft declines (retryable) [#soft-declines-retryable]

Soft declines represent temporary or recoverable conditions where a retry may succeed if you adjust timing, amount, or funding source.

| Response code                | Reason                | Retry? | Timing              | Customer message                                                                |
| :--------------------------- | :-------------------- | :----- | :------------------ | :------------------------------------------------------------------------------ |
| `CARD_DECLINED`              | Generic decline       | Once   | Immediate, then 24h | "Your card was declined. Please try again or use a different payment method."   |
| `INSUFFICIENT_FUNDS`         | Not enough funds      | Yes    | 24–72 hours         | "Insufficient funds. Please try a different card or try again later."           |
| `ISSUER_UNAVAILABLE`         | Bank system down      | Yes    | Exponential backoff | "Your bank is temporarily unavailable. Please try again."                       |
| `TRANSACTION_LIMIT_EXCEEDED` | Velocity/amount limit | Yes    | 1–4 hours           | "Transaction limit exceeded. Please try a smaller amount or contact your bank." |

### Hard declines (do not retry) [#hard-declines-do-not-retry]

Hard declines indicate a terminal decision from the issuer or scheme. Additional retries with the same card are unlikely to succeed and can add risk or noise.

| Response code                    | Reason                        | Action                                                                  |
| :------------------------------- | :---------------------------- | :---------------------------------------------------------------------- |
| `SUSPECTED_FRAUD`                | Fraud detection triggered     | Request alternate payment method immediately. Never retry.              |
| `LOST_STOLEN_CARD`               | Card reported lost or stolen  | Block card, request new payment method. Never retry.                    |
| `CARD_EXPIRED`                   | Card past expiration          | Prompt customer to update card details. Use Account Updater to prevent. |
| `DO_NOT_HONOR`                   | Issuer generic block          | Request a different payment method. Never retry with same card.         |
| `INVALID_ACCOUNT`                | Card number invalid or closed | Request new payment method.                                             |
| `SECURITY_VIOLATION`             | Security policy violation     | Request new payment method.                                             |
| `PICKUP_CARD_SPECIAL_CONDITIONS` | Issuer fraud block            | Request new payment method.                                             |
| `ACCOUNT_CLOSED`                 | Payer account closed          | Request new payment method.                                             |

### System and technical errors (retry with same idempotency key) [#system-and-technical-errors-retry-with-same-idempotency-key]

| Response code           | Retry strategy                                                |
| :---------------------- | :------------------------------------------------------------ |
| `INTERNAL_SERVER_ERROR` | Exponential backoff. Reuse same idempotency key.              |
| `GATEWAY_TIMEOUT`       | Immediate retry 2–3 times. Reuse same idempotency key.        |
| `RATE_LIMITED`          | Exponential backoff (10s, 30s, 1m, 5m). Implement throttling. |

### Customer messaging guidelines [#customer-messaging-guidelines]

**Do:**

* Be specific but non-technical in customer-facing messages.
* Provide clear next steps, such as "Try a different card" or "Contact your bank".
* Offer alternative payment methods.

**Do not:**

* Expose technical error codes or internal decline reasons.
* Reveal fraud detection logic or specific AVS/CVV failure details.
* Use vague messages such as "An error occurred."

> **Info:** **Security note:** Revealing fraud logic helps fraudsters circumvent detection
> systems. Always use generic messaging for fraud-related declines.

## How Expanded Checkout handles declines and retries [#how-expanded-checkout-handles-declines-and-retries]

Payments that are initially declined may be soft declines that can succeed on retry. A well-implemented retry strategy can recover significant revenue, particularly for subscription businesses.

### Idempotency and safe retries [#idempotency-and-safe-retries]

Idempotency keys are the core mechanism that lets Expanded Checkout support safe retries without creating duplicate charges.

* Reusing the same key preserves a single logical transaction, even if the request is sent multiple times, and adds a safety layer around your retry sequence.
* Most merchants apply idempotency keys to all state-changing operations, including create, authorize, capture, refund, and void.
* Idempotency keys are valid for 24 hours. After 24 hours, a reused key is treated as a new transaction.

### Subscription retry schedule [#subscription-retry-schedule]

For recurring billing failures, use a graduated retry schedule with customer communications at each step. Expanded Checkout does not enforce a specific retry schedule. The following pattern illustrates a common approach that balances recovery and customer experience for recurring payments:

| Day    | Action                 | Communication                                              |
| :----- | :--------------------- | :--------------------------------------------------------- |
| Day 0  | Initial charge attempt | —                                                          |
| Day 1  | Retry #1               | Soft notification: "We'll try again soon."                 |
| Day 3  | Retry #2               | Moderate urgency: "Please verify your payment method."     |
| Day 7  | Retry #3               | High urgency: "Service may be suspended." Suspend service. |
| Day 14 | Final retry #4         | Cancellation notice if declined.                           |

#### Guidelines [#guidelines]

* **Maximum retries:** Most merchants attempt 4–5 retries before cancelling the subscription.
* **Hard declines:** In practice, hard declines are treated as terminal decisions, so merchants typically stop retries and ask the customer to update their payment method.
* **Backup payment method:** After the second failed retry, it is common to prompt for a backup payment method rather than waiting until the final attempt.
* **Time and day optimization:** Many merchants distribute retries across different times of day and days of the week, since balances and issuer risk posture vary over time.

## How Expanded Checkout keeps stored cards up to date [#how-expanded-checkout-keeps-stored-cards-up-to-date]

Stored cards introduce risks when they stop working after reissues, expirations, or other card updates. This section explains how network tokenization and the real-time account updater help keep stored payment methods usable over time while reducing declines.

### Network tokenization [#network-tokenization]

Network tokenization replaces a card's Primary Account Number (PAN) with a network-issued token that remains valid even when the physical card expires or is reissued.

**Implementation options:**

* **PayPal Vault:** PayPal manages tokenization end-to-end. Recommended for most partners and merchants. [Save Payment Methods](/v5/save-payment-methods/overview)
* **Third-Party Tokens:** Use your own network tokens with PayPal. [Network Token Processing](/platforms/checkout/advanced/customize/3rd-party-token-processing)

### Real-Time Account Updater (RTAU) [#real-time-account-updater-rtau]

RTAU proactively updates stored card information when cards are replaced, expired, or reissued by the card issuer. This can improve auth rates on recurring and stored-credential transactions.

RTAU is valuable for:

* Subscription and recurring billing businesses
* Merchants storing payment methods for repeat customers

See [Real-Time Account Updater Documentation](/platforms/checkout/advanced/customize/rtau) for more information.

## Security and compliance [#security-and-compliance]

This section outlines the key security and compliance expectations for integrating with Expanded Checkout.

### TLS requirements [#tls-requirements]

Expanded Checkout integrations must follow PayPal's current HTTPS and TLS standards for all API traffic. For the latest requirements on supported TLS versions, cipher suites, and certificate expectations, see:

* [PayPal security guidelines for developers](/security-guidelines)
* [Security guidelines and best practices](/api/rest/reference/info-security-guidelines)

### API key management [#api-key-management]

* Store API credentials in environment variables. Never hard-code them.
* Use separate credentials for sandbox and production environments.
* Rotate keys every 6–12 months.
* Never commit credentials to version control or share through email or chat.
* Apply IP restrictions and least-privilege access principles.

### Authentication and session security [#authentication-and-session-security]

* Passwords must be at least 6 characters, contain alphanumeric characters, and be validated against a list of common passwords.
* Passwords must be transmitted over HTTPS and stored using a non-reversible hashing method, such as bcrypt with a unique salt per user.
* Session tokens must be cryptographically strong, transmitted only over secure sessions, and re-authenticated after 15 minutes of inactivity.
* Implement controls to prevent brute force attacks on login credentials, including account lockout and CAPTCHA mechanisms.

### Fraud prevention [#fraud-prevention]

Implement multiple layers of fraud prevention to protect your integration and your customers:

1. **reCAPTCHA** — Prevents bot-based card testing attacks. [Google reCAPTCHA](https://developers.google.com/recaptcha/intro)
2. **FraudNet** — PayPal's device fingerprinting SDK for risk analysis. [FraudNet Integration](/pay-upon-invoice/fraudnet)
3. **Velocity Limits** — Limit transactions per card, IP address, and email address to detect unusual patterns.
4. **AVS/CVV Verification** — Always collect and verify. Decline after multiple consecutive failures.
5. **Fraud Protection Advanced (FPA)** — ML-powered fraud detection and behavioral analytics. [FPA Documentation](/platforms/checkout/advanced/customize/fraud-protection/fraud-protection-advanced)

### Anti-phishing and site security [#anti-phishing-and-site-security]

* Collect login credentials only on HTTPS pages using Extended Validation (EV) certificates.
* Maintain a process to proactively monitor for and take down spoofing and phishing sites.
* Provide a mechanism for customers to report suspected spoof sites.
* Protect against Cross-Site Scripting (XSS) and Cross-Site Request Forgery (XSRF) with appropriate framework controls. Test periodically with commercial tools, especially on new code deployments.
* Maintain a vulnerability management process covering infrastructure patching and application library updates, with patches prioritized by criticality.

## Monitoring and diagnostics [#monitoring-and-diagnostics]

This section describes how to use monitoring and diagnostics to understand Expanded Checkout behavior and authorization patterns in production.

### Decline reason targets [#decline-reason-targets]

| Decline category   | Acceptable % of total declines | Action if exceeded                  |
| :----------------- | :----------------------------- | :---------------------------------- |
| Insufficient Funds | \< 30%                         | Normal — optimize retry strategy    |
| Suspected Fraud    | \< 10%                         | Review fraud rules and data quality |
| Card Expired       | \< 5%                          | Enable Real-Time Account Updater    |
| AVS/CVV Failure    | \< 5%                          | Improve data collection at checkout |
| System Errors      | \< 2%                          | Investigate technical issues        |

### Critical alerts [#critical-alerts]

Set up real-time alerting for the following thresholds:

#### P0: Page immediately [#p0-page-immediately]

* Authorization rate drops below 75%.
* Overall error rate exceeds 10%.
* Decline volume increases by more than 50% in 1 hour.

#### P1: Warning [#p1-warning]

* Authorization rate drops more than 5% vs. 7-day average.
* Webhook endpoint returns more than 5% errors.
* Any single decline code increases by more than 20%.

### Diagnostic tools [#diagnostic-tools]

* **Decline Analysis Reports:** Access via PayPal Business account under **Reports** > **Attempts and Declines**. See [Attempts and Declines report](/platforms/reports/partner-merchant-reconciliation/attempts-declines) for more details.

### Webhook implementation [#webhook-implementation]

Webhooks are mandatory for production integrations. They are required because customers may not return to the success page, and many payment events are asynchronous, such as 3D Secure authentication, Automated Clearing House (ACH) payments, and disputes.

#### Requirements [#requirements]

* HTTPS endpoint, publicly accessible, returning a `2xx` status within 5–10 seconds.
* Process webhooks asynchronously — do not block the response.
* Verify HMAC signatures on every incoming webhook to confirm it originated from PayPal.
* Implement idempotent webhook processing — PayPal will retry failed deliveries up to 25 times with exponential backoff.

#### Critical events to handle [#critical-events-to-handle]

| Event                       | Action                         |
| :-------------------------- | :----------------------------- |
| `PAYMENT.CAPTURE.COMPLETED` | Fulfill the order.             |
| `PAYMENT.CAPTURE.DENIED`    | Cancel order, notify customer. |
| `PAYMENT.CAPTURE.REFUNDED`  | Notify customer of refund.     |
| `CUSTOMER.DISPUTE.CREATED`  | Gather evidence immediately.   |

## Glossary [#glossary]

| Term        | Definition                                                                                 |
| :---------- | :----------------------------------------------------------------------------------------- |
| AVS         | **Address Verification Service:** validates billing address against issuer records         |
| CIT         | **Customer-Initiated Transaction:** customer is actively present at checkout               |
| CVV/CVC     | **Card Verification Value/Code:** 3–4 digit security code on the card                      |
| 3D Secure   | **3D Secure:** authentication protocol for card-not-present transactions                   |
| Idempotency | Property ensuring the same operation produces the same result when repeated                |
| MIT         | **Merchant-Initiated Transaction:** automated charge without active customer participation |
| PAN         | **Primary Account Number:** the full card number                                           |
| PSD2        | **Payment Services Directive 2:** EU regulation requiring Strong Customer Authentication   |
| RTAU        | **Real-Time Account Updater:** automatic card detail refresh on stored payment methods     |
| SCA         | **Strong Customer Authentication:** PSD2 two-factor authentication requirement             |

## Related resources [#related-resources]

* [PayPal Developer Security Guidelines](/api/rest/reference/info-security-guidelines)
* [3D Secure Integration](/expanded/3d-secure/)
* [SCA payment indicators](/platforms/checkout/advanced/customize/sca-payment-indicators)
