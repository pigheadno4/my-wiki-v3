---
title: "Adyen · Passkey authentication"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/3d-secure/passkeys"
raw_files:
  - "adyen/docs/issuing/3d-secure/passkeys/2026-12-27.md"
tags: [adyen, issuing, docs]
---

## Overview

The December 27, 2026 Adyen Issuing guide explains how cardholders can register a passkey during 3D Secure authentication for an online payment and use biometrics or a PIN to authenticate later transactions on the same device. It also covers authentication failures and how to request passkey deletion (lines 15–19, 33–39, 63–79 and 81–91).

## Key takeaways

Before registration, you must enroll the cardholder’s cards in 3D Secure using one-time password authentication (OTP). Passkeys are unsupported for transactions enrolled using out-of-band authentication (OOB). Only native password managers built by the operating system or hardware manufacturer are supported. The limit is five passkeys per card. Contact Adyen Support to request more (lines 25–29).

At the first online payment that redirects the cardholder to the 3D Secure page, the cardholder can register after successfully completing the OTP Strong Customer Authentication (SCA) challenge. Selecting Continue without passkey leaves OTP in use for future transactions. To register, the cardholder selects Create passkey, sets up biometrics if supported or must set up a PIN if biometrics are unavailable, then authenticates with the new credential. On success, the cardholder receives confirmation of creation and selects Continue. The password manager saves the passkey (lines 33–63).

For later transactions on the same device, the cardholder selects Authenticate with Passkey when prompted and provides the registered biometrics or PIN. After successful authentication, selecting Continue completes SCA and makes the payment ready for authorization. If authentication fails, the cardholder can retry or use OTP (lines 67–79).

Contact Adyen Support to delete a passkey. Reasons include a lost, stolen or unused device, reaching the five-passkey limit when another is needed, or wanting to stop using passkeys on that device. Once deleted, the passkey can no longer authenticate transactions. The cardholder must use OTP for future transactions on that device (lines 83–91).

> [!warning] Contradiction
> Conflict in the wiki’s reading of the December 27 guide concerns what counts as a new SCA challenge. The overview says that subsequent same-device transactions use biometrics or a PIN instead of a new SCA challenge (line 19). The procedure still tells the cardholder to authenticate when prompted and says that selecting Continue after success completes the SCA challenge (lines 67–75). The wiki therefore reads passkey reuse as replacing the usual OTP step, without assuming that later payments bypass SCA or receive authorization automatically.

## Related

- [[adyen]] · [[adyen-issuing]]

## Raw Sources

- [[raw/adyen/docs/issuing/3d-secure/passkeys/2026-12-27|December 27, 2026 snapshot]]
