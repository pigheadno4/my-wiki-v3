---
title: "Adyen Issuing: Enroll cards in 3D Secure"
type: source
date_ingested: 2026-10-19
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/3d-secure"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/issuing/3d-secure/2026-12-27.md"
  - "adyen/docs/issuing/3d-secure/2026-09-15.md"
tags: [adyen, issuing, 3d-secure, authentication, sca]
---

## Overview

The 2026-12-27 Adyen Issuing guide requires 3D Secure enrollment when the platform issues cards in the EEA or UK and those cards support online payments in either region. The platform’s API credential needs the Bank SCA Webservice Role (lines 19–39).

## Key takeaways

Choose how to authenticate cardholders before they start paying with newly issued cards (lines 72–74). For password and OTP, add the cardholder’s mobile number and password at issuance. For out-of-band authentication, register an eligible device so the cardholder can use a passcode or biometrics in the platform’s secure app (lines 43–46).

For passkeys, register the device and browser. At first card transaction authentication, the cardholder is prompted to create a passkey. They can reuse the registered biometrics or PIN on the same device and browser (line 47).

Out-of-scope or exempt payments proceed to authorisation without a 3D Secure challenge. Approval remains a separate decision (lines 49–53). Exclusions cover cards issued or acquirers based outside both regions, merchant-initiated recurring or subscription payments except initial setup, and mail or telephone orders (lines 55–62).

Possible exemptions include secure corporate virtual-card payments, low risk under transaction risk analysis and amounts below EUR 30. For low-value payments, Adyen requires SCA when consecutive transactions total more than EUR 100 (lines 64–70).

> [!info] Documentation changes
> The 2026-09-15 guide listed two enrollment methods, password with OTP and out-of-band authentication (lines 43–46). The 2026-12-27 guide retains both and adds passkeys as a third method, with creation prompted at first authentication and reuse described for the same device and browser (lines 43–47). Both Next steps sections still label only OTP and out-of-band authentication as required and tell the platform to choose a method (2026-09-15 lines 71–85, 2026-12-27 lines 72–86). Those labels do not establish that both methods are mandatory or that passkeys are unavailable. Enrollment conditions and credential requirements remain unchanged (both captures lines 29–39), as do the exclusions, exemptions, low-value thresholds and progression to authorisation (2026-09-15 lines 48–69, 2026-12-27 lines 49–70).

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Issuing guide (last modified and captured 2026-09-15) describes enrolling **Adyen-issued cards** for cardholder authentication during online payments. Adyen acts on the **issuer** side here; the processing merchant's **acquirer** appears separately in the guide's transaction-scope and exemption discussion. 3D Secure authentication is a step before the separate Issuing payment **authorisation** decision, not proof of an authorised or captured payment. See [[adyen]] and [[adyen-issuing]].

### Key takeaways · 2026-09-15

- **Conditional enrollment:** The captured guide says enroll an issued card in 3D Secure when **both** conditions hold: cards are issued within the EEA or UK, and they can be used for online payments within the EEA or UK. It frames the purpose as two-factor cardholder authentication under PSD2/SCA. The Issuing integration's API credential needs the **Bank SCA Webservice Role** to enroll cards. These dated statements are source scope, not a current legal determination for a particular program.
- **Issuer-side methods:** The guide offers password plus one-time password (OTP), using cardholder mobile phone and password data, or out-of-band (OOB) authentication after registering an eligible cardholder device. An enrolled OTP cardholder is prompted for password and phone OTP; an enrolled OOB cardholder completes the challenge in the platform's secure application with a passcode or biometrics. Enrollment and a completed challenge are different events.
- **Challenge versus payment outcome:** The page explicitly says not all EEA/UK online payments trigger 3D Secure. When an online payment is out of PSD2 SCA scope or exempt, Adyen does not require the OTP/password or OOB challenge and the payment proceeds to **authorisation**. Skipping a challenge is not an authorisation approval, and a passed authentication does not itself establish capture or settlement.
- **Scope and exemptions:** The page lists cards issued outside the EEA/UK, an **acquirer** based outside the EEA/UK, merchant-initiated recurring/subscription transactions (**excluding the initial setup transaction**), and MOTO as out of scope. It separately lists possible in-scope exemptions: low value, secure corporate virtual-card payment, and low-risk transaction risk analysis. Adyen may apply exemptions or the acquirer may request them; the guide directs readers to their Adyen contact to check applicability. Its EUR 30 / cumulative EUR 100 low-value thresholds are part of this dated snapshot, not a universal live rule.

### Detail locators · 2026-09-15

- Dated issuer-card enrollment conditions and SCA factor framing: pinned raw lines 19–32.
- Issuing integration role and OTP versus OOB enrollment methods: pinned raw lines 34–46.
- Challenge-free payments proceeding to separate authorisation: pinned raw lines 48–52.
- Out-of-scope issuer/acquirer geography, MIT initial-transaction exception, and MOTO: pinned raw lines 54–61.
- Conditional exemptions and low-value thresholds: pinned raw lines 63–69.

### Related · 2026-09-15

- [[source-adyen-docs-issuing-3d-secure-password-otp]] — card authentication data, OTP delivery and authentication outcomes.
- [[source-adyen-docs-issuing-payment-stages]] — later authorisation reservation and capture/debit stages.

## Raw Sources

- [[raw/adyen/docs/issuing/3d-secure/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/issuing/3d-secure/2026-09-15|Adyen Issuing 3D Secure enrollment, captured 2026-09-15]]
