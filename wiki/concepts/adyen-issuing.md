---
title: "Adyen Issuing"
type: concept
category: technology
tags: [adyen, issuing, cards, balance-platform]
---

## Definition

Adyen Issuing is a platform-facing card program for creating virtual and physical cards for users. The 2023-modified overview captured 2026-09-15 describes a balance-platform model with an `accountHolder`, a funds-holding `balanceAccount`, and a card `paymentInstrument` associated with that balance account. It also describes platform-side authorization decisions or optional automatic transaction rules, plus a company liable balance account for loading cards and balance transfers. [[source-adyen-docs-issuing]]

## Evidence boundary

The overview says an Issuing integration must accept and handle webhooks for asynchronous events, including payments, captures and refunds. Its EEA, UK and US support list is a dated snapshot; the page does not establish current availability, a particular platform's eligibility, PCI scope for a particular use case, an active issued card, successful authorization, capture or settled funds. Keep Issuing separate from Business accounts and Capital; their own guides govern those products.

## December 27, 2026 guide revisions

> [!warning] Contradiction
> **Lifetime limits.** September described declines when limits were met. The December overview allows the transaction that reaches the exact lifetime limit. At equality, `maxUsage` suspends the payment instrument while `limitUsage` leaves it active but unable to transact. Both decline excess. After raising a `maxUsage` limit, reactivate the instrument before reuse. The Customer Area maximum-usage guidance describes suspension on reaching the lifetime limit. [[source-adyen-docs-issuing-authorisation-transaction-rules]] · [[source-adyen-docs-issuing-authorisation-transaction-rules-create-and-manage]]
>
> **Combining conditions.** The overview requires all conditions in a rule to match. The Customer Area instructions say any condition triggers the outcome. Confirm the combination behavior before deploying a rule with several conditions. [[source-adyen-docs-issuing-authorisation-transaction-rules]] · [[source-adyen-docs-issuing-authorisation-transaction-rules-create-and-manage]]
>
> **3D Secure enrollment.** For cards issued in the EEA or UK that support online payments in either region, the December guide requires enrollment. September listed OTP and out-of-band authentication (OOB). December adds passkeys and still instructs the platform to choose a method. The December device-registration guide separately requires OOB enablement for users in the EEA and UK. The guides do not establish whether OTP or passkeys alone satisfy that regional instruction. Enabling OOB does not require its use on every transaction. Exempt or out-of-scope payments proceed to authorization without a 3D Secure challenge. Authorization remains a separate decision. [[source-adyen-docs-issuing-3d-secure]] · [[source-adyen-docs-issuing-3d-secure-oob-auth-sdk-register-devices]]
>
> **Device registration.** The September guide prohibited registering a device twice. December discourages repeat registration on the recommended `/scaDevices` route and retains the prohibition for deprecated `/registeredDevices`. On the recommended route, submit the first association request within three minutes of registration. The change alone does not establish how many devices can share a card. [[source-adyen-docs-issuing-3d-secure-oob-auth-sdk-register-devices]]

For recurring top-ups, use the stage table to interpret the webhook examples. Both `received` and `authorised` are outgoing, while `booked` is incoming. The guide’s broader statement that direction changes with every status change does not match that sequence. [[source-adyen-docs-issuing-add-manage-funds-top-ups-top-up-webhooks]]

> [!warning] Contradiction
> **US onboarding.** The September 15 and December 27 verification guides both say existing Adyen for Platforms or Issuing integrations have no additional requirements. December also specifies a US Customer Identification Program disclosure for all financial products. For US users outside hosted onboarding, present the disclosure before collecting any personal information. If the disclosure shares a location with those fields, put it first. Adyen checks the onboarding flow. The general statement does not waive this specific requirement. [[source-adyen-docs-issuing-verification-requirements]]

> [!warning] Contradiction
> In the Balance Platform v2 TEST references, the September 15 creation tables and November 3 single-rule read, update and delete tables allowed `enforceSCA` only for `requestType` set to `authentication`. December 27 also allows `authorization`. The references retain the 3D Secure prompt on a rule match with that outcome and decline on authentication failure or timeout. A returned configuration does not establish a particular card transaction’s outcome. [[source-adyen-api-explorer-balanceplatform-latest-post-transactionrules]] [[source-adyen-api-explorer-balanceplatform-latest-get-transactionrules-transactionruleid]] [[source-adyen-api-explorer-balanceplatform-latest-patch-transactionrules-transactionruleid]] [[source-adyen-api-explorer-balanceplatform-latest-delete-transactionrules-transactionruleid]]
>
> The lists for a balance platform, account holder and payment instrument (November 2) and a payment instrument group (November 3) show the same expansion on December 27 and add `limitUsage` to the types. These documentation dates do not establish rollout timing. [[source-adyen-api-explorer-balanceplatform-latest-get-balanceplatforms-id-transactionrules]] [[source-adyen-api-explorer-balanceplatform-latest-get-accountholders-id-transactionrules]] [[source-adyen-api-explorer-balanceplatform-latest-get-paymentinstruments-id-transactionrules]] [[source-adyen-api-explorer-balanceplatform-latest-get-paymentinstrumentgroups-id-transactionrules]]

For authorized card users, the November wiki overstated the ID distinction. Both November 2 and December 27 name the path parameter `paymentInstrumentId` and describe the returned IDs as legal entity IDs. Neither specifies cross-resource constraints on account-holder or balance-account IDs. [[source-adyen-api-explorer-balanceplatform-latest-get-paymentinstruments-paymentinstrumentid-authorisedcardusers]]

> [!warning] Contradiction
> **Issuing disputes.** The earlier wiki treated different lists on POST and GET as contradictory. Compare the September 15 and December 27 `POST /disputes` tables instead. December adds `cancelled` and `notAsDescribed` and changes `other` from beta to deprecated. Both dates prohibit creating or submitting `other`. Only `draft` can be set for the optional status at creation. Neither capture specifies a default. [[source-adyen-api-explorer-transfers-api-latest-post-disputes]]
>
> The wiki finds unresolved differences in the December 27 creation instructions.
>
> - For `notAsDescribedInfo.evidenceOfNegotiationsWithMerchant`, the request reference requires the flag when more than 120 days have passed since both `lastExpectedDate` and transaction processing. The guide uses `dateReceived` and transaction processing for creation and editing. Its creation table separately lists `lastExpectedDate` without a `dateReceived` row. The governing date remains unclear. [[source-adyen-api-explorer-transfers-api-latest-post-disputes]] [[source-adyen-docs-issuing-raise-disputes-not-as-described]]
> - For `cancelledInfo`, the request reference requires `lastExpectedDate` for goods. It exempts `descriptionOfIssue` for timeshare or guaranteed-reservation services when `didCardholderCancelBeforeShipment` is false. The guide’s creation table marks the description required without this exception and gives no condition for requiring `lastExpectedDate`. An unmarked field alone is insufficient evidence that it can be omitted. [[source-adyen-api-explorer-transfers-api-latest-post-disputes]] [[source-adyen-docs-issuing-raise-disputes-cancelled]]
>
> - **Cancellation details.** For `cancelledInfo` the POST reference requires `whoCancelled` for timeshare or other (`other`) services or when `didCardholderReceiveGoods` is false. It requires `wasCancellationPolicyProvided` for nonreceipt, cardholder cancellation before shipment or a guaranteed reservation. The creation guide assigns the latter three conditions to `whoCancelled` and omits the policy flag from its creation table. Its nonreceipt example lacks the flag. The wiki cannot establish which conditions the service enforces. [[source-adyen-api-explorer-transfers-api-latest-post-disputes]] [[source-adyen-docs-issuing-raise-disputes-cancelled]]
> - **Returns.** For `notAsDescribedInfo`, both require `returnMethod` when `didCardholderReturn` is true. The POST reference lists `faceToFace`, `fedEx`, `dhl`, `ups`, `postalService` and `other`. The guide lists `FF`, `FE`, `D`, `U`, `P` and `O` for creation and editing. The accepted creation encoding remains unresolved. [[source-adyen-api-explorer-transfers-api-latest-post-disputes]] [[source-adyen-docs-issuing-raise-disputes-not-as-described]]
> - **Other `notAsDescribedInfo` creation conditions.** For `dateOfCancellation` the POST reference specifies cardholder cancellation. The guide describes a cardholder cancelling an undelivered purchase for which the merchant charged them. The reference requires `didCardholderReturn` for goods or `defectiveMerchandise`, while the guide gives the goods condition. The reference requires `goodsOrServices` when `disputeDueTo` is `notAsDescribed`, while the guide marks it required. The reference requires `isNonFiatOrNft` for services and `reasonMerchantRefused` when `attemptedToReturn` is true. The guide gives no service-specific condition for the first and adds a goods condition for the second. Missing conditions do not establish permission to omit fields. [[source-adyen-api-explorer-transfers-api-latest-post-disputes]] [[source-adyen-docs-issuing-raise-disputes-not-as-described]]
>
> **Passkeys.** The wiki flags an ambiguity in the December 27 guide. The overview describes reuse without a new SCA challenge, while the procedure still describes completing the challenge. A cardholder who registers a passkey after successful OTP authentication can reuse it on that device and authenticate with biometrics or a PIN when prompted. Skipping registration leaves OTP in use. Transactions enrolled for out-of-band authentication are excluded. Completing authentication does not establish payment authorization. [[source-adyen-docs-issuing-3d-secure-passkeys]]

**iOS secured sessions.** Use a fresh session for each card and operation. The PIN change guide gives a five-minute limit and permits only one use. Neither reveal guide states that lifetime. Delete the decrypted PIN or card details from app memory after displaying them to the cardholder. [[source-adyen-docs-issuing-manage-card-data-change-pin-sessions]] [[source-adyen-docs-issuing-manage-card-data-reveal-card-details-sessions]] [[source-adyen-docs-issuing-manage-card-data-reveal-pin-sessions]]

## Sources

- [[source-adyen-docs-issuing-3d-secure-passkeys]] — 2026-12-27 · This Adyen Issuing guide covers cardholder passkey registration and reuse for online 3D Secure payments on cards enrolled with OTP.
- [[source-adyen-docs-issuing-manage-card-data-change-pin-sessions]] — 2026-12-27 · This Adyen Issuing guide explains how cardholders can change an Adyen-issued card's PIN in your iOS app using secured sessions and the Issuing SDK.
- [[source-adyen-docs-issuing-manage-card-data-reveal-card-details-sessions]] — 2026-12-27 · This Adyen Issuing guide explains how cardholders can reveal their card details in an iOS app using secured sessions and the Adyen Issuing SDK.
- [[source-adyen-docs-issuing-manage-card-data-reveal-pin-sessions]] — 2026-12-27 · This Adyen Issuing guide explains how cardholders reveal their card PIN in an iOS app using secured sessions and the Adyen Issuing SDK.
- [[source-adyen-docs-issuing-raise-disputes-cancelled]] — 2026-12-27 · This Adyen Issuing guide covers raising and submitting API disputes on a cardholder’s behalf for goods or services cancelled by the cardholder or merchant.
- [[source-adyen-docs-issuing-raise-disputes-customer-area]] — 2026-12-27 · This Adyen Issuing guide explains how to raise and track individual disputes on behalf of cardholders in the Customer Area.
- [[source-adyen-docs-issuing-raise-disputes-not-as-described]] — 2026-12-27 · This Adyen Issuing API guide covers raising and submitting a `notAsDescribed` dispute on a cardholder’s behalf for goods or services.
- [[source-adyen-docs-issuing-tokens-digital-wallet-in-app-push-provisioning]] — 2026-12-27 · This Adyen Issuing guide explains how cardholders can add an Adyen-issued card from your app to Apple Pay on iOS or Google Pay on Android using push provisioning.
- [[source-adyen-docs-issuing-tokens-digital-wallet-wallet-provisioning]] — 2026-12-27 · This Adyen Issuing guide covers pull provisioning of Adyen-issued cards initiated by cardholders in Apple Wallet.

- [[source-adyen-api-explorer-transfers-api-latest-patch-disputes-id]] — 2026-11-07 Issuing raised-dispute PATCH in the Raise disputes API v4 at a `transfers-api` BTL URL: draft information update or irreversible submit/close, with attachments before submit; 200 is not a scheme or financial outcome.

> [!warning] Contradiction
> The PATCH request table calls `status` an object while the 200 response table calls it a string; the captured reference does not resolve the input representation. [[source-adyen-api-explorer-transfers-api-latest-patch-disputes-id]]


- [[source-adyen-api-explorer-transfers-api-latest-get-disputes-id]] — 2026-11-07-captured Raise disputes API v4 GET of one Issuing dispute by ID, with optional status and reason details; `other` is marked deprecated and cannot be newly created/submitted. The older POST reference calls `other` beta and lists fewer types, so current creation support is unresolved.


- [[source-adyen-api-explorer-transfers-api-latest-delete-disputes-disputeid-attachments-attachmentid]] — 2026-11-07-captured Raise disputes API v4 reference at a `transfers-api` URL for removing an attachment from a raised dispute; Adyen may retain the file for compliance.


- [[source-adyen-api-explorer-transfers-api-latest-get-disputes-disputeid-attachments-attachmentid]] — 2026-11-07-captured Raise disputes API v4 GET of one attachment by dispute and attachment IDs; the response has type, Base64 content and filename, not dispute outcome or payment proof.

> [!warning] Contradiction
> This attachment GET reference says Base64 content must have no line breaks but also says not to use Java's `Base64.NO_WRAP` or equivalent. The capture does not resolve the encoder guidance. [[source-adyen-api-explorer-transfers-api-latest-get-disputes-disputeid-attachments-attachmentid]]


- [[source-adyen-api-explorer-transfers-api-latest-post-disputes-disputeid-attachments]] — 2026-11-07-captured Raise disputes API v4 Test/Live route for attaching Base64 evidence to a raised Issuing dispute; `200` has an optional attachment ID and does not establish submission or dispute outcome.

> [!warning] Contradiction
> The `content` field says Base64 must have no line breaks or wrapping, yet also says not to use Java `Base64.NO_WRAP` or its equivalent. The capture does not reconcile those instructions. [[source-adyen-api-explorer-transfers-api-latest-post-disputes-disputeid-attachments]]


- [[source-adyen-api-explorer-transfers-api-latest-get-disputes-disputeid-attachments]] — 2026-11-07-captured Raise disputes API v4 GET list of attachments for a raised Issuing dispute ID, at a `transfers-api` URL; 200 has no response-body schema and does not establish chargeback or payment outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-delete-registereddevices-id]] — 2026-11-03-captured Balance Platform API v2 TEST DELETE of an SCA-device registration for a specified payment instrument, with required device and instrument IDs; bodyless 204 does not document wider association propagation or authentication outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-patch-registereddevices-deviceid-associations]] — 2026-11-03-captured Balance Platform API v2 TEST PATCH to complete a registered SCA device's association with payment instruments using SDK authentication data; no later card authentication or transaction outcome is established.


- [[source-adyen-api-explorer-balanceplatform-latest-post-registereddevices-deviceid-associations]] — 2026-11-03-captured Balance Platform API v2 TEST POST initiating association of a registered SCA device with up to five payment-instrument IDs; optional SDK input continues the flow, so 200 is not completed association or authentication.


- [[source-adyen-api-explorer-balanceplatform-latest-patch-registereddevices-id]] — 2026-11-03-captured Balance Platform API v2 TEST PATCH SCA-device-registration completion reference also applicable to Adyen-issued cards; the optional `success` field is worded as initiation, and the Issuing guide uses an explicit `success: true` check.


- [[source-adyen-api-explorer-balanceplatform-latest-patch-networktokens-networktokenid]] — 2026-11-03-captured Balance Platform API v2 TEST PATCH reference for network-token status updates (`active`, `suspended`, or irreversible `closed`); its optional `status` table conflicts with the Issuing guide's required instruction, and the guide's curl path differs from the API operation. Its `202` entry gives no success body or completion timing.


- [[source-adyen-api-explorer-balanceplatform-latest-delete-scadevices-deviceid]] — 2026-11-03-captured Balance Platform API v2 TEST DELETE reference for one SCA device by `deviceId`; bodyless 204 reports deletion, without documenting association propagation or authentication outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-get-networktokens-networktokenid]] — 2026-11-03-captured Balance Platform API v2 TEST GET for one network token by token ID, with optional status and payment-instrument link, and conditional short-lived role-gated device phone; readback is not provisioning, activation or payment proof.


- [[source-adyen-api-explorer-balanceplatform-latest-patch-transactionrules-transactionruleid]] — 2026-12-27 · The 2026-12-27 Adyen Balance Platform API v2 TEST reference covers updating an existing transaction rule by ID through PATCH /transactionRules/{transactionRuleId}.


- [[source-adyen-api-explorer-balanceplatform-latest-get-cardorders-id-items]] — 2026-11-03-captured Balance Platform API v2 TEST GET reference for one card order’s paginated items, optional delivery fields and card/PIN label mismatch; readback is not delivery or transaction-outcome proof.


- [[source-adyen-api-explorer-balanceplatform-latest-get-paymentinstrumentgroups-id-transactionrules]] — 2026-12-27 · The 2026-12-27 Balance Platform API v2 TEST reference documents GET /paymentInstrumentGroups/{id}/transactionRules for retrieving group rules and omits the bypass-specific instructions documented on 2026-11-03.

> [!warning] Contradiction
> The November 3 wiki overstated the ambiguity in the payment instrument group GET reference. Its general `ruleRestrictions` description called for one or more conditions, but its specific `bypass` instruction required the overridden rule ID in `overridesRule` and an empty `ruleRestrictions` object. December 27 retains the optional override field and general description but drops that specific instruction. Neither GET reference establishes valid write inputs or a change in runtime enforcement. [[source-adyen-api-explorer-balanceplatform-latest-get-paymentinstrumentgroups-id-transactionrules]]


- [[source-adyen-api-explorer-balanceplatform-latest-delete-transactionrules-transactionruleid]] — 2026-12-27 · The 2026-12-27 Balance Platform API v2 TEST reference covers DELETE /transactionRules/{transactionRuleId} for deleting one transaction rule by ID.


- [[source-adyen-api-explorer-balanceplatform-latest-get-transactionrules-transactionruleid]] — 2026-12-27 · The 2026-12-27 Adyen Balance Platform API v2 TEST reference documents GET /transactionRules/{transactionRuleId} for retrieving one transaction rule’s configuration.


- [[source-adyen-api-explorer-balanceplatform-latest-get-paymentinstrumentgroups-id]] — 2026-11-02-captured Balance Platform API v2 TEST GET readback for one payment instrument group and its platform/transaction variant; readback does not establish instrument activation or transaction outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-get-paymentinstruments-id-networktokenactivationdata]] — 2026-11-02-captured Balance Platform API v2 TEST GET reference for Adyen-issued payment-instrument network-token activation data used by provisioning SDKs; `sdkInput` is response-optional but needed for SDK initialization, and retrieval is not token activation.


- [[source-adyen-api-explorer-balanceplatform-latest-get-paymentinstruments-id-networktokens]] — 2026-11-02-captured Balance Platform API v2 TEST GET network-token list by payment instrument, with separate token statuses and conditional time-limited role-gated device phone; readback is not card-transaction proof.


- [[source-adyen-api-explorer-balanceplatform-latest-post-paymentinstruments-id-networktokenactivationdata]] — 2026-11-02-captured Balance Platform API v2 TEST POST for wallet network-token provisioning data, with `sdkOutput` table/prose requiredness tension and optional response `sdkInput` needed by the SDK; 200 does not prove token activation or payment.


- [[source-adyen-api-explorer-balanceplatform-latest-get-paymentinstruments-id-transactionrules]] — 2026-12-27 · The December 27, 2026 Adyen Balance Platform API v2 TEST reference documents GET /paymentInstruments/{id}/transactionRules for retrieving rule configurations associated with a payment instrument.


- [[source-adyen-api-explorer-balanceplatform-latest-post-balanceaccounts-balanceaccountid-recurringtopups]] — 2026-11-02-captured Balance Platform API v2 TEST recurring-top-up POST; 200 and an ID are request evidence, while the created Configuration webhook confirms asynchronous creation and later transfer/credit remain separate; threshold equality wording differs from the linked Issuing guide.


- [[source-adyen-api-explorer-balanceplatform-latest-get-paymentinstruments-id]] — 2026-11-02-captured Balance Platform API v2 TEST GET for one card or bank-account payment instrument's identity, linked balance account and reported status; readback and the active/expired sample do not prove current usability or payment outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-get-paymentinstruments-id-reveal]] — 2026-11-02-captured Balance Platform API v2 TEST GET for role-gated PAN/CVC2/expiry readback by payment-instrument ID; distinct from the separate encrypted POST reveal route, and not proof of display, card activation or payment.


- [[source-adyen-api-explorer-balanceplatform-latest-delete-balanceaccounts-balanceaccountid-recurringtopups-topupid]] — 2026-11-02-captured Balance Platform API v2 TEST deletion of one balance-account recurring top-up configuration; bodyless 204 does not establish funds reversal or bank movement.


- [[source-adyen-api-explorer-balanceplatform-latest-patch-balanceaccounts-balanceaccountid-recurringtopups-topupid]] — 2026-11-02-captured Balance Platform API v2 TEST PATCH reference for an existing recurring top-up configuration, amount/trigger/status readback and illustrative 422 failures; omitted-status default conflicts with the paired inactive response example, and update success is not booked credit.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-balanceaccountid-recurringtopups]] — 2026-11-02-captured Balance Platform API v2 TEST GET for one balance account's configured recurring top-ups, with cursor pagination and trigger/status fields; readback is not a funds-transfer or booked-credit result.


- [[source-adyen-api-explorer-balanceplatform-latest-get-paymentinstruments-paymentinstrumentid-authorisedcardusers]] — 2026-12-27 · The 2026-12-27 Adyen Balance Platform API v2 TEST reference documents GET /paymentInstruments/{paymentInstrumentId}/authorisedCardUsers for retrieving the legal entity IDs of a card’s authorized users.


- [[source-adyen-api-explorer-balanceplatform-latest-delete-paymentinstruments-paymentinstrumentid-authorisedcardusers]] — 2026-11-02-captured Balance Platform API v2 TEST DELETE reference for a card payment instrument's assigned authorized-user list; 204 shows operation success, not card deletion or payment outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-patch-paymentinstruments-paymentinstrumentid-authorisedcardusers]] — 2026-11-02-captured Balance Platform API v2 TEST PATCH for replacing a card's authorized legal-entity user list; `legalEntityIds` is marked optional, omitted/empty behavior is unspecified, and 204 is update success rather than card or payment outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-post-paymentinstruments-paymentinstrumentid-authorisedcardusers]] — 2026-11-02-captured Balance Platform API v2 TEST POST for assigning legal-entity users to a card payment instrument; card use requires `authorisedPaymentInstrumentUser` capability, and bodyless 204 does not prove activation or transaction outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-get-accountholders-id-transactionrules]] — 2026-12-27 · The 2026-12-27 Adyen Balance Platform API v2 TEST reference describes GET /accountHolders/{id}/transactionRules for retrieving an account holder’s associated transaction rules.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceaccounts-id-paymentinstruments]] — 2026-11-02-captured Balance Platform API v2 TEST paginated list of card or bank-account payment instruments linked to a balance account, with status and resource IDs; readback does not establish card activation or transaction outcome.


- [[source-adyen-api-explorer-balanceplatform-latest-get-balanceplatforms-id-transactionrules]] — 2026-12-27 · The 2026-12-27 Adyen Balance Platform API v2 TEST reference documents GET /balancePlatforms/{id}/transactionRules for listing a balance platform’s transaction rule configurations.


- [[source-adyen-api-explorer-transfers-api-latest-get-disputes]] — 2026-09-15-captured Issuing Raise disputes API v4 `GET /disputes` list reference at a `transfers-api` URL, with optional filters and pagination; 200 has no response-body schema and this is separate from funds-movement Transfers API.


- [[source-adyen-api-explorer-transfers-api-latest-post-disputes]] — 2026-12-27 · The 2026-12-27 Adyen Issuing API Explorer reference covers POST /disputes on the Test and Live /btl/api/v4 servers for raising a transaction dispute.


- [[source-adyen-api-explorer-transfers-api-latest-overview]] — 2026-09-15-captured Raise disputes API v4 Issuing catalog at a `transfers-api` URL, listing dispute and attachment routes, credentials and TEST/LIVE bases; it is distinct from the funds-movement Transfers API.


- [[source-adyen-api-explorer-acs-webhook-latest-post-balanceplatform-authentication-relayed]] — 2026-09-15-captured ACS OOB authentication decision webhook: HTTP 200 plus required refused/proceed decision within two seconds, distinct from later cardholder challenge completion or payment authorisation; request example omits schema-required environment and type.


- [[source-adyen-api-explorer-acs-webhook-latest-post-balanceplatform-authentication-created]] — 2026-09-15-captured ACS `balancePlatform.authentication.created` outcome event for authenticated, rejected or error cardholder authentication; the introduction also mentions expiry without an `expired` status literal, and 2xx receipt is separate from payment authorisation.


- [[source-adyen-api-explorer-acs-webhook-latest-overview]] — 2026-09-15-captured Authentication webhooks v1 catalog listing cardholder-authentication created and out-of-band relayed POST routes; payload, response and decision timing require child references.


- [[source-adyen-api-explorer-relayed-authorisation-webhooks-latest-overview]] — 2026-09-15-captured Authorization webhooks v4 overview listing the relayed authorisation request route; payload, decision and timing rules require its endpoint reference.


- [[source-adyen-api-explorer-relayed-authorisation-webhooks-latest-post-balanceplatform-authorisation-relayed]] — 2026-09-15-captured Issuing relayed-authorisation request/response contract: HTTP 200 with nested decision within two seconds or fallback; optional response parent versus required nested status and separate guide response-shape/1500 ms tensions remain visible.


- [[source-adyen-api-explorer-dispute-webhooks-latest-post-balanceplatform-dispute-updated]] — 2026-09-15-captured Balance Platform dispute-updated incoming webhook contract for request information and optional dispute/transaction/status fields; update receipt is not a dispute decision or financial outcome.


- [[source-adyen-api-explorer-dispute-webhooks-latest-overview]] — 2026-09-15-captured Dispute webhooks v4 catalog for raised-dispute creation/update and resulting chargeback notifications, listing created/updated routes without payload or outcome detail.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-networktoken-updated]] — 2026-09-15-captured incoming network-token provisioning-status event contract, with optional network-token and payment-instrument IDs, authentication, wallet/risk detail and no payment-result proof; its `requiresAuthentication` decision spelling conflicts with the Issuing webhook guide's `requireAuthentication`.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-cardorder-updated]] — 2026-09-15-captured card-order status webhook with optional card/PIN delivery fields and separate produced/shipped examples; both `card.status` and `card.trackingNumber` are labeled PIN delivery despite the card parent/example, and examples do not prove cardholder delivery.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-paymentinstrument-updated]] — 2026-09-15-captured Balance Platform incoming payment-instrument-updated webhook contract for card or bankAccount resources, with optional resource object, conditional required identifiers and irreversible `closed` status; the suspended-card example is not payment proof.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-networktoken-created]] — 2026-09-15-captured Issuing network-token provisioning event contract for payment-instrument, decision, authentication, validation and wallet-scoped fields; creation label alone does not prove usable token.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-cardorder-created]] — 2026-09-15-captured physical-card order creation webhook contract; processing and rejected delivery examples show that order creation is separate from card/PIN delivery, and the card-status table duplicates PIN labels.


- [[source-adyen-api-explorer-balanceplatform-webhooks-latest-post-balanceplatform-balanceaccount-recurringtopup-updated]] — 2026-09-15-captured API Explorer event contract for a successful recurring top-up configuration update, separate from direct-debit transfer and booked-credit events.


- [[source-adyen-api-explorer-balanceplatform-latest-post-transactionrules]] — 2026-12-27 · The 2026-12-27 Adyen Balance Platform API v2 TEST reference describes how a platform creates scoped transaction rules through POST /transactionRules.


- [[source-adyen-api-explorer-balanceplatform-latest-post-registereddevices]] — 2026-09-15-captured Balance Platform API v2 TEST reference for initiating an eligible issued-card SCA-device registration with SDK output; initiation is separate from completed enrollment.


- [[source-adyen-api-explorer-balanceplatform-latest-post-pins-reveal]] — 2026-09-15-captured Balance Platform API v2 TEST reference for role-gated encrypted card PIN-block retrieval; the returned block and token are not a plaintext PIN or proof of user display.


- [[source-adyen-api-explorer-balanceplatform-latest-post-paymentinstruments-reveal]] — 2026-09-15-captured Balance Platform API v2 test-server encrypted PAN/CVC/expiry reveal reference; its credential-role label differs from the separate Issuing guide, and ciphertext response does not prove cardholder display or payment.


- [[source-adyen-api-explorer-balanceplatform-latest-post-pins-change]] — 2026-09-15-captured Balance Platform API v2 test-server `POST /pins/change` contract for a card's encrypted PIN-change request and role prerequisite; its 200 response may report `completed`, `pending`, or `unavailable`.


- [[source-adyen-api-explorer-balanceplatform-latest-post-paymentinstruments]] — 2026-09-15-captured Balance Platform API v2 TEST card/business-account payment-instrument creation contract, with conditional card authentication, country-dependent status defaults and restricted POST-response PAN/CVC; examples do not prove activation or payment.


- [[source-adyen-api-explorer-balanceplatform-latest-post-paymentinstrumentgroups]] — 2026-09-15-captured Balance Platform API v2 group-creation reference for grouping payment instruments and possible transaction-rule scope; creation alone does not attach cards or apply rules, and generic error examples concern payment instruments.


- [[source-adyen-api-explorer-balanceplatform-latest-get-registereddevices]] — 2026-09-15-captured Balance Platform API v2 TEST reference for paginated SCA-device lookup by required payment-instrument ID; a successful list read is not registration or authentication proof.


- [[source-adyen-api-explorer-balanceplatform-latest-get-publickey]] — 2026-09-15-captured Balance Platform API v2 test-server `GET /publicKey` reference for purpose-specific RSA keys used in PIN change, PIN reveal, and PAN reveal; response includes key expiry, while generic error examples do not establish endpoint-specific card operations.


- [[source-adyen-api-explorer-balanceplatform-latest-get-cardorders]] — 2026-09-15-captured Balance Platform API v2 GET card-order list reference for optional filters, pagination and order dates; status-case and generic error-example mismatches limit interpretation.


- [[source-adyen-docs-issuing-verification-requirements-required-kyc-information]] — 2023-modified, 2026-09-15-captured Issuing KYC field matrix by entity type and country/region, with required, conditional, optional and not-applicable statuses; linked conditions are not expanded in the capture.


- [[source-adyen-docs-issuing-authentication-label]] — 2026-09-15 title-only Issuing capture headed `process payments label`; no behavioral or API evidence.


- [[source-adyen-docs-issuing-build-user-dashboards]] — 2026-09-15 Issuing user-dashboard hub linking the Transaction component and component-library guides; navigation, not transaction-outcome proof.


- [[source-adyen-docs-issuing-card-on-file-tokens]] — 2026-09-15 merchant card-on-file network-token guide for inactive creation, scheme merchant allowlist, activation/closure and webhooks; valid-token payment sketch is narrower than full Issuing authorisation.


- [[source-adyen-docs-issuing-manage-card-data-change-pin-ios-sdk]] — 2026-09-15-captured iOS 13+ Card Reveal SDK PIN-change route with role, PEM key, encrypted request outputs and pending/unavailable status boundary.


- [[source-adyen-docs-issuing-manage-card-data-reveal-card-details-ios-sdk]] — 2026-09-15 Issuing iOS Card Reveal SDK guide for encrypted PAN/CVC/expiry retrieval and client display; public-key representation wording differs from its JWK request.


- [[source-adyen-docs-issuing-manage-card-data-reveal-card-details]] — 2026-09-15 Issuing Configuration API guide for role-gated encrypted PAN/CVC/expiry reveal to a cardholder app or website, with `panReveal` purpose and test/SDK example boundaries.


- [[source-adyen-docs-issuing-manage-card-data-reveal-pin]] — 2026-09-15-captured Issuing PIN-reveal guide for Configuration API role/key, encrypted block retrieval and client display; its final RSA/ECB-with-AES-key wording conflicts with its generated-key description.


- [[source-adyen-docs-issuing-manage-card-data-change-pin]] — 2026-09-15-captured Issuing PIN-change encryption and Configuration API guide, including public-key expiry, role prerequisite, request-status boundary and encrypted-key wording.


- [[source-adyen-docs-issuing-manage-card-data]] — 2026-12-27 · The 2026-12-27 Adyen Issuing Manage card data guide covers cardholder access to card details and PIN management, including optional SDK secured sessions.

- [[source-adyen-docs-issuing-manage-card-data-reveal-pin-ios-sdk]] — 2026-09-15-captured iOS 13+ Card Reveal SDK PIN-display flow with PIN Reveal role, public-key/session-key exchange, encrypted PIN block and client decryption; SDK release version unspecified.



- [[source-adyen-docs-issuing-components-overview-after-payment]] — 2026-09-15-captured after-payment component route linking the Transactions filter/export/detail guide; this page itself is navigation only.


- [[source-adyen-docs-issuing-components-overview-before-payment]] — 2026-09-15 Issuing before-payment component index: account-holder legal-entity verification context and Transfer Instrument bank-account/verification UI, with links to detailed guides.


- [[source-adyen-docs-issuing-report-types-balance-platform-accounting-report-cash-management]] — 2026-09-15-captured Accounting Report cash-management guide for balance columns, bank/internal-transfer classification and internal-transfer example rows; internal-transfer reference-matching prose differs from the shown two-account table.


- [[source-adyen-docs-issuing-report-types-balance-platform-accounting-report-authorization-rate]] — 2026-09-15-captured Issuing Accounting Report field note for acquirer-sent context used in authorization-refusal investigation; no rate formula or measured outcome.


- [[source-adyen-docs-issuing-report-types]] — 2022-modified, 2026-09-15-captured Issuing report index for accounting, balances, instruments and received payments with CSV/TSV formats; dedicated Received Payments guide marks that report deprecated.


- [[source-adyen-docs-issuing-add-manage-funds-process-payments-make-a-payment]] — 2026-09-15 Issuing guide for online/Terminal API payments from customers whose revenue can fund issued cards; distinguishes channel-specific setup and amount units, and flags unlabeled split data in its example.


- [[source-adyen-docs-issuing-balance-updates]] — 2026-09-15 Issuing pilot overview for scoped Balance webhook subscription, settings and inheritance; its all-conditions statement conflicts with an any-condition row in the linked configuration guide.


- [[source-adyen-docs-issuing-settle-funds]] — 2026-09-15-captured merchant-account-to-balance-platform settlement guide for configurable delay, net payable batches and configured balance accounts; hotel example has a SEK/EUR currency error.


- [[source-adyen-docs-issuing-components-overview]] — 2026-09-15 Issuing-path UI component catalog for Transfer Instrument and Transactions, server-created role-bearing sessions and client initialization, with Adyen for Platforms-linked region wording.


- [[source-adyen-docs-issuing-add-manage-funds-top-ups]] — 2020-modified, 2026-09-15-captured recurring top-up overview: bank-source direct-debit request into balance account, fixed/target amount, schedule/threshold checks and source-instrument ID; captured schedule requiredness and threshold equality wording need care.


- [[source-adyen-docs-issuing-report-types-payment-instrument-report]] — 2022-modified, 2026-09-15-captured Issuing Payment Instrument Report guide for scheduled/manual card-inventory snapshots, point-in-time statuses and account-holder/balance-account link fields; sample columns vary by platform settings.


- [[source-adyen-docs-issuing-add-manage-funds-process-payments]] — 2026-09-15-captured Enterprise Issuing acquired-payment funding route: merchant account after fees to net settlement batches and configured balance account, with batch-level webhook/report reconciliation and a hotel-example currency inconsistency.


- [[source-adyen-docs-issuing-raise-disputes-attach-supporting-information]] — 2026-09-15 Issuing dispute-evidence attachment guide for Base64 upload, retrieval, list and deletion; preserves pre-submission recommendation, per-file limits and possible retention after delete.


- [[source-adyen-docs-issuing-balance-updates-use-cases]] — 2026-09-15-captured pilot balance-webhook examples for platform, account-holder and balance-account thresholds; JPY numeric example and account-targeted event identity need care.


- [[source-adyen-docs-issuing-webhook-types]] — 2020-modified, 2026-09-15-captured Issuing webhook-family catalog for configuration, balance, transfer, dispute and report events; payment webhooks deprecated, with second-chargeback naming/mapping differences from the related dispute guide.


- [[source-adyen-docs-issuing-balance-updates-manage-balance-webhook]] — 2026-09-15-captured pilot guide for Issuing balance-webhook setting lookup, PATCH condition replacement/deactivation and DELETE; removing the last condition widens notifications to all balance changes in scope.


- [[source-adyen-docs-issuing-balance-updates-configure-balance-webhook]] — 2026-09-15-captured pilot Balance webhook subscription and Configuration API settings guide for balance-change notifications; prose and curl example differ on endpoint path.


- [[source-adyen-docs-issuing-add-manage-funds-funds-transfers]] — 2026-12-27 · The 2026-12-27 Adyen Issuing guide covers verified external bank funding and internal push and pull transfers between balance accounts on the same balance platform.


- [[source-adyen-docs-issuing-report-types-received-payments-report]] — 2021-modified, 2026-09-15-captured deprecated card-payment report guide; points to the Accounting Report and qualifies selected-day status by a two-week generation recommendation.


- [[source-adyen-docs-issuing-raise-disputes-manage-disputes]] — 2026-12-27 · Adyen Issuing’s 2026-12-27 Raise disputes API guide covers editing, submitting and permanently closing draft raised disputes.


- [[source-adyen-docs-issuing-report-types-balance-platform-accounting-report-payment-lifecycle]] — 2022-modified, 2026-09-15-captured Accounting Report row examples for issued-card capture, partial capture/expiry, cancellation, adjustment and refund; cancellation prose conflicts with its captured row.


- [[source-adyen-docs-issuing-add-manage-funds-external-bank-transfer]] — 2026-09-15 Issuing push-funding guide: onboarded external bank account to Adyen funding account, then booking to the account holder's primary balance account after matching; verification and booked-webhook availability gates.


- [[source-adyen-docs-issuing-add-manage-funds-top-ups-sign-terms-of-service]] — 2026-12-27 · Adyen Issuing guide to accepting directDebit contract terms for recurring top-ups configured through the API, including Embedded issuing.


- [[source-adyen-docs-issuing-raise-disputes-fraud]] — 2026-09-15 Issuing cardholder fraud-dispute guide: card closure, transaction-linked draft/review/submission, report-only option and ARN-linked outcome tracking; source leaves no-transaction reporting versus required transactionId unresolved.


- [[source-adyen-docs-issuing-webhook-types-network-tokens-events]] — 2026-03-16-modified, 2026-09-15-captured issuer-side wallet-network-token created/updated webhook guide; created is inactive even with approval, later updated confirms active or closed lifecycle states.


- [[source-adyen-docs-issuing-raise-disputes]] — 2026-12-27 · The 2026-12-27 Adyen Issuing guide covers raising and tracking cardholder disputes for captured Adyen-issued card payments through the API or Customer Area.


- [[source-adyen-docs-issuing-3d-secure-oob-auth-sdk-authenticate-cardholders]] — 2023-modified, 2026-09-15-captured Issuing OOB Authentication SDK challenge guide: relayed webhook, SDK output, ACS finalization deadlines and outcome webhook; flags the troubleshooting guide's broad no-webhook conflict.


- [[source-adyen-docs-issuing-transactions]] — 2020-modified, 2026-09-15-captured Transfers API guide for platform/account-holder/balance-account transaction queries, pagination and incoming/outgoing booked-funds interpretation; examples span more than issued-card payments.


- [[source-adyen-docs-issuing-raise-disputes-duplicate]] — 2026-09-15 duplicate-charge dispute guide for same-card or two Adyen-issued-card charges, matched transaction IDs/amounts, draft evidence and irreversible submission, followed by status and ARN reconciliation. Sample boolean/type discrepancies require schema verification.


- [[source-adyen-docs-issuing-tokens-digital-wallet]] — 2026-09-15-captured Issuing digital-wallet network-token provisioning guide for prerequisites, inactive creation, risk-based activation/authentication or closure, and related webhooks.


- [[source-adyen-docs-issuing-add-manage-funds-top-ups-top-up-webhooks]] — 2026-12-27 · Adyen Issuing’s 2026-12-27 guide covers webhooks for recurring top-up configuration changes and the direct debits they trigger.


- [[source-adyen-docs-issuing-webhook-types-fund-transfers-webhooks]] — 2020-modified, 2026-09-15-captured Issuing bank-transfer webhook guide: outgoing and incoming balance-account states, later transaction events and possible post-booking outgoing failure.


- [[source-adyen-docs-issuing-tokens-digital-wallet-authentication-data]] — 2023-modified, 2026-09-15-captured Issuing guide for phone/email authentication data and OTP during digital-wallet card addition; its creation-time wording is qualified by the later card-update route.


- [[source-adyen-docs-issuing-3d-secure-oob-auth-sdk-register-devices]] — 2026-12-27 · Adyen Issuing guide to iOS and Android OOB Authentication SDK device registration using recommended /scaDevices and deprecated /registeredDevices.


- [[source-adyen-docs-issuing-raise-disputes-not-delivered]] — 2026-09-15 Issuing non-delivery dispute guide: merchant-contact/refund checks, draft evidence and cardholder review, irreversible submission, and later webhook/ARN reconciliation; examples do not prove outcome.


- [[source-adyen-docs-issuing-report-types-balance-platform-accounting-report]] — 2026-09-15-captured Balance Platform Accounting Report guide for transfer/transaction reconciliation, CET report window and column definitions; `cancelled` rows can have a Transaction Id without money movement.


- [[source-adyen-docs-issuing-add-manage-funds-top-ups-manage-recurring-top-ups]] — 2026-12-27 · Adyen Issuing’s 2026-12-27 guide covers recurring balance-account top-up management through the API for Embedded issuing and through the API or Customer Area for Enterprise issuing.


- [[source-adyen-docs-issuing-tokens-digital-wallet-apple-pay-provisioning]] — 2023-modified, 2026-09-15-captured work-in-progress SDK guide for issuer-app and direct-Wallet Apple Pay card provisioning, activation data and extension time limits.


- [[source-adyen-docs-issuing-add-manage-funds-top-ups-create-recurring-top-ups]] — 2026-12-27 · The 2026-12-27 Adyen Issuing guide covers recurring direct debit top-ups for balance accounts, including API-only setup for Embedded issuing and the Enterprise issuing Customer Area flow.


- [[source-adyen-docs-issuing-components-overview-before-payment-transfer-instrument-component]] — 2026-09-15 Issuing-path Transfer Instrument Configuration/Management component guide for bank-account onboarding, scoped sessions, user events, and verification/payout outcome boundaries.


- [[source-adyen-docs-issuing-3d-secure-oob-auth-sdk-manage-devices]] — 2026-12-27 · The 2026-12-27 Adyen Issuing OOB Authentication SDK guide covers recommended legal-entity SCA device management and the deprecated payment-instrument flow.


- [[source-adyen-docs-issuing-manage-network-tokens]] — 2026-09-15-captured Issuing guide for card-linked digital-wallet network-token lookup, asynchronous status updates and example transaction rules; flags path/type inconsistencies and the authorization-rule versus token-count-limit ambiguity.


- [[source-adyen-docs-issuing-webhook-types-payment-events]] — 2020-modified, 2026-09-15-captured Issuing payment-event webhook guide for transfer states, scheme advice, capture variants including forced capture, expiry and unlinked refunds.


- [[source-adyen-docs-issuing-network-tokens]] — 2026-09-15-captured Issuing overview of wallet and merchant card-on-file network tokens for Adyen-issued cards, prerequisites and inactive/active/suspended/permanently closed lifecycle.


- [[source-adyen-docs-issuing-balance-types]] — 2026-09-15-captured Issuing-path balance-type definitions, per-currency lookup routes and worked examples; printed formulas conflict with example values.


- [[source-adyen-docs-issuing-add-manage-funds]] — 2026-09-15-captured Issuing funding-routes overview: verified external bank transfer, internal balance-platform transfer, and conditional booking of Adyen-acquired payment revenue.


- [[source-adyen-docs-issuing-verification-requirements-reference-additional-products-brand-specific-industry-codes]] — 2026-09-15 Issuing-path brand-specific IC/MCC selection note; captured page omits the promised accepted-values list and gives a conditional pre-onboarding approval contact.


- [[source-adyen-docs-issuing-verification-requirements-reference-additional-products-industry-codes]] — 2026-09-15-captured Issuing industry-code guidance; the accepted-code list is absent from the raw snapshot, leaving its footnotes unanchored.


- [[source-adyen-docs-issuing-onboard-users-onboarding-steps]] — 2026-09-15 Issuing verification-requirements selector; hosted v4 is selected, but location and entity type are missing, so the capture contains no concrete checklist.


- [[source-adyen-docs-issuing-manage-access]] — 2026-09-15-captured Issuing Customer Area and team-access overview; initial admin verification, dashboard functions, role links and a web-service-user terminology conflict with the API-credential guide.


- [[source-adyen-docs-issuing-manage-liable-accounts]] — 2026-09-15 Adyen guide distinguishing the platform-owned main liable balance account from the reserved incorrect-splits account and its internal-transfer correction route.


- [[source-adyen-docs-issuing-3d-secure-oob-auth-sdk]] — 2023-modified, 2026-09-15-captured issuer-side OOB Authentication SDK overview for device registration and SCA factors; source notes companion installation guide's Adyen for Platforms integration requirement.


- [[source-adyen-docs-issuing-manage-access-webservice-roles]] — 2022-modified, 2026-09-15-captured Balance Platform credential role catalog for configuration, PAN/CVV response access, SCA device registration, risk rules and Transfers API, with Platforms/key and v1 limits.


- [[source-adyen-docs-issuing-3d-secure-troubleshooting]] — 2024-modified, 2026-09-15-captured Issuing 3D Secure failure, card-block and soft-decline guide; its broad no-webhook statement conflicts with the OTP guide's authentication-outcome webhook.


- [[source-adyen-docs-issuing-account-holder-status]] — 2026-09-15-captured account-holder status, Adyen-initiated suspension/closure inheritance and split routing; its inactive-card table conflicts with create/manage-cards guidance.


- [[source-adyen-docs-issuing-authorisation]] — 2023-modified, 2026-09-15-captured Issuing authorization flow: mandatory Adyen checks, optional platform transaction rules and relayed decisions with a 2000 ms response window/fallback, followed by possible scheme-advice precedence.


- [[source-adyen-docs-issuing-3d-secure-oob-auth-sdk-install-sdk-mobile]] — 2026-12-27 · Adyen Issuing’s mobile Authentication SDK installation guide covers native Android and iOS prerequisites for out-of-band cardholder authentication with Adyen for Platforms.


- [[source-adyen-docs-issuing-3d-secure]] — 2026-12-27 · The 2026-12-27 Adyen Issuing guide covers 3D Secure enrollment for Adyen-issued cards, including passkey authentication and EEA and UK transaction scope.


- [[source-adyen-docs-issuing-payment-stages-authorisation-holds]] — 2026-12-27 · The 2026-12-27 Adyen Issuing guide covers authorisation holds on Adyen-issued Visa and Mastercard cards, including Visa Japan matching rules.


- [[source-adyen-docs-issuing-kyc-verification-codes]] — 2024-modified, 2026-09-15-captured overview of Issuing/Platforms verification code structure, account-holder capability `problems` retrieval and separate general/suberror/remediating-action catalogues.


- [[source-adyen-docs-issuing-account-structure-resources-issuing-enterprise]] — 2026-09-15 Enterprise Issuing account-structure guide for organization-funded employee cards, acquiring versus verified-bank top-ups, conditional regional/stores rules, and merchant-to-balance-account settlement mapping.


- [[source-adyen-docs-issuing-authorisation-scheme-advice]] — 2026-09-15-captured Issuing guide to post-initial scheme authorization advice, final status/reserved-balance precedence, additional transfer webhooks, Customer Area history and additive accounting rows.


- [[source-adyen-docs-issuing-verification-overview]] — 2023-modified, 2026-09-15-captured Issuing verification overview for capability checks, re-verification, version-qualified deadlines and status/webhook boundaries.


- [[source-adyen-docs-issuing-verification-requirements-reference-additional-products]] — 2026-09-15 Issuing-path business-line industry-code and source-of-funds reference; its Issuing no-additional-requirements claim conflicts with the card-issuing SOF section, and its processed-funds field paths differ.


- [[source-adyen-docs-issuing-authorisation-transaction-rules-examples]] — 2022-modified, 2026-09-15-captured illustrative Issuing rule payloads for channel, MCC/country, velocity, scoped limits and scores; time-window prose/JSON differ and some payloads are incomplete.


- [[source-adyen-docs-issuing-payment-stages]] — 2019-modified, 2026-09-15-captured Issuing payment-stage guide for reserved authorisation, merchant capture, scheme advice, forced-capture liabilities and refund-request webhooks.


- [[source-adyen-docs-issuing-validation-checks]] — 2021-modified, 2026-09-15-captured Issuing validation-result/type and refusal-reason catalog, including conditional relayed-authorisation stand-in fallback.


- [[source-adyen-docs-issuing-manage-balance-accounts]] — 2026-09-15-captured Issuing Configuration API and Customer Area guide for creating, viewing and updating user balance accounts, with a zero-balance prerequisite for permanent closure.


- [[source-adyen-docs-issuing-manage-access-api-credentials-web-service]] — 2026-09-15-captured balance-platform web-service/LEM credential lifecycle; Issuing-path page with an Adyen for Platforms-only requirements table.


- [[source-adyen-docs-issuing-verification-overview-capabilities]] — 2024-modified, 2026-09-15-captured Issuing-path account-holder capability catalog, verification statuses, allowed/enabled controls and per-card/day levels.


- [[source-adyen-docs-issuing-authorisation-transaction-rules-view-available-limits]] — 2026-12-27 · The 2026-12-27 Adyen Issuing guide explains how to look up available amount and count limits for an individual issued card.


- [[source-adyen-docs-issuing-kyc-insights]] — 2026-09-15-captured Customer Area KYC analytics guide for role-gated balance-platform onboarding cohorts, verification attempts/time, historical error categories and daily refresh.


- [[source-adyen-docs-issuing-onboard-users-customize-hosted-onboarding]] — 2026-09-15-captured hosted-onboarding theme, locale, settings, test-bank and debug guide shared by Issuing and Adyen for Platforms; debug reports contain sensitive data.


- [[source-adyen-docs-issuing-kyc-verification-codes-general-verification-errors]] — 2021-modified, 2026-09-15-captured code catalog for broad Issuing/Platforms `verificationErrors`, possible suberrors and remediating-action links; includes capability-disallowed, missing-data, contract and review cases.


- [[source-adyen-docs-issuing-3d-secure-password-otp]] — 2021-modified, 2026-09-15-captured Issuing guide for cardholder password and SMS/email OTP authentication data, separate authorisation, and outcome webhooks.


- [[source-adyen-docs-issuing-verification-requirements]] — 2026-12-27 · The 2026-12-27 Adyen Issuing verification guide covers user information requirements and US CIP disclosure timing for custom onboarding.


- [[source-adyen-docs-issuing-kyc-verification-codes-remediating-actions]] — 2021-modified, 2026-09-15-captured Issuing-path remediation action-code catalog for verification errors/suberrors; source flags conditional messages and duplicate `2_198`.


- [[source-adyen-docs-issuing-payment-stages-check-details-payment]] — 2019-modified, 2026-09-15-captured guide to Transfers API/Customer Area payment-detail lookup and webhook tracking, with a Platforms-integration requirement and conflicting list-query examples.


- [[source-adyen-docs-issuing-authorisation-transaction-rules]] — 2026-12-27 · Adyen Issuing’s 2026-12-27 Use transaction rules guide covers authorization, authentication and tokenization decisions and usage limits based on authorized transactions.

- [[source-adyen-docs-issuing-authorisation-relayed-authorisation]] — 2023-modified, 2026-09-15-captured platform webhook decision guide with 2000 ms response/fallback wording, endpoint/configuration requirements, and response-shape example conflict; validation-checks separately says 1500 ms stand-in.



- [[source-adyen-docs-issuing-onboard-users-terms-of-service]] — 2026-09-15 Issuing-path Terms of Service guide for determining required document types, presenting them and recording acceptance by an individual or organizational signatory; its requirements table says Adyen for Platforms and its test-type response conflicts with its example.


- [[source-adyen-docs-issuing-manage-legal-entities]] — 2026-09-15-captured Issuing guide to API legal-entity creation and API, Customer Area, or Hosted onboarding viewing and updating, including verification and main-entity type-change boundaries.

- [[source-adyen-docs-issuing-account-structure-resources-legal-entity-management]] — 2026-09-15-captured Issuing account-structure reference defining legal entity, verified payout transfer instrument, supporting document, and business line resources for user verification.



- [[source-adyen-docs-issuing-onboard-users-components]] — 2026-12-27 · The 2026-12-27 Adyen Issuing onboarding components overview directs platforms to the Transfer Instrument component for adding and verifying bank accounts.

- [[source-adyen-docs-issuing-onboard-users]] — 2023-modified, 2026-09-15-captured hosted versus API-only user onboarding guide, with dated location/feature limits and v4 issuing business-line/source-of-funds requirements; prose/table differ on the Adyen-processed-funds field path.



- [[source-adyen-docs-issuing-create-cards]] — Adyen Issuing create-cards guide (captured 2026-09-15): virtual versus physical `paymentInstrument` responses, manufacturing and authorized-user requirements.


- [[source-adyen-docs-issuing-manage-account-holders]] — 2023-modified, 2026-09-15-captured Issuing account-holder management guide for creation, capability verification, status transitions, close order, and KYC views.


- [[source-adyen-docs-issuing-kyc-verification-codes-sub-errors]] — 2021-modified, 2026-09-15-captured Issuing-path KYC suberror catalog for granular causes, linked action codes and the `1_5052` setup stop condition.


- [[source-adyen-docs-issuing-authorisation-transaction-rules-create-and-manage]] — 2026-12-27 · The 2026-12-27 Adyen Issuing guide covers creating and managing transaction rules through Customer Area and the Balance Platform Configuration API.


- [[source-adyen-docs-issuing-verification-requirements-document-requirements]] — 2023-modified, 2026-09-15-captured Issuing verification document-upload requirements after automatic verification fails, including document categories and section-specific conditions.


- [[source-adyen-docs-issuing-test-verification-errors]] — 2026-09-15 Adyen test-environment guide for forcing legal-entity, document and transfer-instrument verification suberrors, reading account-holder/GET results, and simulating remediation; excludes hosted onboarding.


- [[source-adyen-docs-issuing-account-structure-resources-issuing-embedded]] — 2026-09-15-captured account-structure guide for embedded Issuing with acquiring versus verified-transfer-instrument top-ups, platform/user resource ownership and separate user-funds/card-linked balance accounts; salon example has a food-and-delivery wording mismatch.


- [[source-adyen-docs-issuing-account-structure-resources]] — 2026-09-15-captured Issuing account-structure guide for enterprise versus embedded funding roles, merchant-account connection, and user/liable balance-platform resources.


- [[source-adyen-docs-issuing-integration-checklist]] — Adyen Issuing integration and go-live checklist (captured 2026-09-15): test setup, account-holder verification, card/payment checks and separate live transition.


- [[source-adyen-docs-business-accounts-compliance-guidelines-account-statements]] — 2026-12-27 · Adyen’s guide captured on 2026-12-27 covers statement templates for EU and US Bank Accounts, UK Business Accounts and Adyen Issuing card programs.


- [[source-adyen-docs-issuing-get-started]] — Adyen Issuing get-started webpage (captured 2026-09-15): contact-led design, test integration, and separate live-account setup.

- [[source-adyen-docs-issuing-manage-cards]] — 2019-modified, 2026-09-15-captured card-management guide for inactive-only balance-account reassignment, activation, reversible suspension, irreversible closure, and Customer Area payment viewing.


- [[source-adyen-docs-issuing-verification-requirements-data-formats-per-country]] — 2024-modified, 2026-09-15-captured country/region format reference for Issuing and Platforms verification data, including field-specific format exceptions and document conditions.



- [[source-adyen-docs-issuing]] — 2023-modified, 2026-09-15-captured Issuing overview for card-program purpose, core balance-platform resources, authorization options, webhooks and conditional PCI scope.

## Related

- [[adyen-financial-products]] — umbrella product family.
- [[adyen-platforms]] — platform context.
- [[adyen]] — provider context.
