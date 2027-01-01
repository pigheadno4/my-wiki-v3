---
title: "Stripe — Security at Stripe"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/security"
raw_files:
  - "stripe-security-2026-11-07.md"
tags: [stripe, security]
---

## Overview

The November 7, 2026 snapshot described Stripe’s organization-wide compliance programs, product safeguards, isolated card data vault and internal security controls. It distinguished Stripe’s own PCI certification from the assistance it offered businesses based on their integration method.

## Key takeaways and detail locators

- A PCI-certified auditor certified Stripe as a PCI Service Provider Level 1. The audit covered the Card Data Vault and secure development of integration code. Stripe identified the appropriate PCI validation form based on the integration and offered Dashboard assistance with the Self-Assessment Questionnaire for users of Elements, Checkout, Terminal SDKs or Stripe mobile libraries. (L17–23)
- Stripe reported that annual SOC 1 and SOC 2 Type II reports were available on request. Its public SOC 3 report covered security, availability and confidentiality controls. (L27–29)
- Stripe described Terminal as certified to EMVCo Levels 1 and 2 and PCI PA-DSS. It described its information security policies and their design as aligned with the NIST Cybersecurity Framework. It also reported CBPR and PRP certifications and compliance with the EU-US Data Privacy Framework, its UK Extension and the Swiss-US Data Privacy Framework. (L33–41)
- The Dashboard supported passkeys, hardware security keys, TOTP and SMS for multifactor authentication. Stripe recommended passkeys or hardware keys for phishing resistance and advised using SMS only as a last resort. It supported SAML 2.0 single sign-on and described central authentication policy enforcement through an identity provider when using SSO with SCIM. Stripe verified account access before responding to support requests made outside the signed-in Dashboard. (L55–57)
- Dashboard controls included employee roles, restricted API keys, location-based key access policies and exportable security logs. Stripe described automatic email alerts for logins from unknown IP addresses and devices, monitoring for exposed merchant API keys and advising users to rotate compromised keys. (L61–69, L81)
- Stripe required HTTPS across its services, used HSTS and blocked requests using TLS versions below 1.2. It used mutual TLS for all internal server-to-server communications. (L73–75)
- Stripe described separate infrastructure for storing, decrypting and transmitting primary account numbers, with no credentials shared with its other services. A dedicated team managed the vault in an isolated AWS environment. Access was limited to a small number of specially trained engineers and reviewed quarterly. (L89)
- Stripe encrypted card numbers at rest with AES-256, stored decryption keys on separate machines and tokenized card numbers internally. Internal servers and daemons could not obtain plaintext card numbers. They could request that cards be sent to a service provider on a static allowlist. (L91)
- Stripe described regular infrastructure testing, employee authentication using SSO, hardware-token two-factor authentication and device-certificate mTLS, and additional permissions for sensitive or out-of-scope systems. Code underwent multiparty review and automated testing, with changes recorded in an immutable, tamper-evident log. (L85, L95–99)
- Security reviews included threat modeling and defining trust boundaries. Stripe required annual employee security education, automatically removed inactive access and required human review for actions in the most sensitive infrastructure areas. The guide also described its on-call security teams and vulnerability disclosure and reward program. (L103–119)

## Related

- [[stripe]]
- [[stripe-security]]

## Raw Sources

- [[raw/stripe-security-2026-11-07|security · 2026-11-07]]
