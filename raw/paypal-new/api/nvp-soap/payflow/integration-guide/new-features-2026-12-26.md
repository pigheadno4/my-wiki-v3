<!-- Source URL: https://developer.paypal.com/api/nvp-soap/payflow/integration-guide/new-features.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: New features
---

# New features (/api/nvp-soap/payflow/integration-guide/new-features)



These are the newest features or services for the Payflow Gateway.

* [Payflow carding module](#payflow-carding-module)
* [Card on file](#card-on-file)
* [Online refunds](#online-refunds)
* [Strong customer authentication](#strong-customer-authentication)
* [Payflow SDK](#payflow-sdk)

> **Note:** **Tip:** For other changes and revisions to the developer guide, see [Payflow revision history](/api/nvp-soap/payflow/integration-guide/reference/revision-history/).

## Payflow carding module [#payflow-carding-module]

Payflow has updated and improved its carding module to help you better protect your account from the increasing number of carding attacks by bots.

> **Note:** **Important:** As we match the aggressive nature of bots, false positives may block normal processing of your account. Also, it is possible that due to the constant changes in the way bots card, that we will be unable catch all carding attempts. The most common type of carding to catch is called "slow" carding.  It is still your responsibility to monitor the activity on your account and be on the look out for any type of fraudulent activity.

Triggering the carding module returns a response of `RESULT=170&RESPMSG=Fraudulent activity detected: Carding` and sends an email to all the administrators on your account, notifying them of the activity.

> **Note:** **Tip:** We suggest the following:
>
> 1. Review the users on your account and make any needed changes to your users, contact information, or roles.
> 2. Add `noreply@paypal.com` to your address book or whitelist so you receive important status updates and notifications from the carding module.

For an example notification email, see [Carding modules email](/api/nvp-soap/payflow/integration-guide/reference/carding-module-email).

## Card on file [#card-on-file]

A [card on file](/api/nvp-soap/payflow/integration-guide/card-on-file/) (CoF) transaction is one in which a cardholder authorizes a merchant to store their payment details and bill the stored account.

Currently supported processors:

* American Express
* FISERV Nashville
* FISERV North
* Paymentech Salem
* TSYS

The Payflow SDKs have been updated to support CoF. See the [Payflow Gateway SDK](https://github.com/paypal/payflow-gateway) on GitHub for updates.

## Online refunds [#online-refunds]

Today, cardholders have real-time, 24/7 access to their online banking apps through smartphones and other devices. They're more aware than ever of how quickly purchase information is updated to their account. They've also become increasingly aware that the same flow of information doesn't exist on purchase returns (credits) or refunds.

Card brands have introduced an authorization on credit transactions as an answer to that imbalance. This provides card issuers with real-time information about returns to their cardholders. For more information, see [Online refunds](/api/nvp-soap/payflow/integration-guide/submit-transactions/#online-refunds).

## Strong customer authentication [#strong-customer-authentication]

If your bank requires you to support [3D Secure 2](https://3dsecure2.com/) (3DS2) and payment services directive 2 (PSD2) customer verification, we've implemented the following for certain processors:

* [Card on file](/api/nvp-soap/payflow/integration-guide/card-on-file/) (CoF)
* [3D-secure v2](/api/nvp-soap/payflow/3d-secure-mpi/#how-to-send-3-d-secure-authentication-data) using a directory service provider, previously known as an MPI.
* [Strong customer authentication (SCA)](/api/nvp-soap/payflow/sca-exemptions/)

## Payflow SDK [#payflow-sdk]

The [Payflow SDK](https://github.com/paypal/payflow-gateway) includes all of these new features and services and is now open-sourced.
