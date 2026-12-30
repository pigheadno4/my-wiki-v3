## What's Changed
<a id="whats-changed"></a>

This unreleased range from `v32.2.0` to `HEAD` adds recurring top-up and sweep-execution webhooks, Checkout tax utilities, and richer payment and transfer data. It also hardens HMAC validation and fixes UTF-8 response decoding. Review the compatibility notes before upgrading; the Node.js requirement remains `>=18`.

**Table of contents**

- [What's Changed](#whats-changed)
- [Breaking Changes 🛠](#breaking-changes)
- [New Features 💎](#new-features)
- [Fixes ⛑️](#fixes)
- [Contributor Notes 🔧](#contributor-notes)
- [Other Changes 🖇️](#other-changes)
- [PRs 📋️](#prs)
- [Contributors](#contributors)

## Breaking Changes 🛠
<a id="breaking-changes"></a>

### Legal Entity Management API

- Allow `SoleProprietorship.countryOfGoverningLaw` to be omitted and widen `BankAccountInfoAccountIdentificationClass.discriminator` from `string` to `string | undefined`. Under strict TypeScript checks, handle `undefined` when reading either member. ([#1806](https://github.com/Adyen/adyen-node-api-library/pull/1806))

### Session Authentication API

- Make `AuthenticationSessionRequest.allowOrigin` optional in the TypeScript model; update code that assumes it is always a `string`. Continue supplying it for Platform Experience and Onboarding components: omitting it produces an unusable session token. ([#1794](https://github.com/Adyen/adyen-node-api-library/pull/1794))

### Terminal Cloud API

- Throw during `TerminalCloudAPI` construction when `terminalApiCloudEndpoint` is missing, instead of failing on a later request. Configure a valid LIVE `region` or an explicit endpoint before constructing the service; this change does not introduce a default region. Related issue: [#1785](https://github.com/Adyen/adyen-node-api-library/issues/1785). ([#1796](https://github.com/Adyen/adyen-node-api-library/pull/1796))

### Other

- Reject empty, odd-length, quoted, whitespace-padded, or non-hex HMAC keys with an error in `calculateHmacSignature`, `calculateHmac`, `validateHMAC`, `validateHMACSignature`, and the already-deprecated `validateBankingHMAC`. Keys are not trimmed. Validators now accept only the exact base64 signature, using constant-time comparison; non-string signatures return `false` where comparison is reached. Prefer `validateHMACSignature(key, signature, data)` over `validateBankingHMAC`, whose key is its second argument. Fix issue [#1816](https://github.com/Adyen/adyen-node-api-library/issues/1816). ([#1817](https://github.com/Adyen/adyen-node-api-library/pull/1817))

## New Features 💎
<a id="new-features"></a>

### ACS Webhooks

- Add `ChallengeInfo.FlowEnum.OtpPhoneFl` (`OTP_PHONE_FL`) and `PasskeyTriggerFl` (`PASSKEY_TRIGGER_FL`) for SMS challenges without a passcode and passkey challenges. ([#1811](https://github.com/Adyen/adyen-node-api-library/pull/1811))

### Checkout API

- Add Canadian pay-by-bank direct debit through `PayByBankCADirectDebitDetails` (`paybybank_ca`) and the `PaymentRequestPaymentMethod` union, and add `PaymentDetails.TypeEnum.Satispay` (`satispay`). ([#1793](https://github.com/Adyen/adyen-node-api-library/pull/1793))
- Add `OpiRequest` and `OpiResponse` to request issuer identifiers and transaction tokens through `PaymentRequest.opi` and `StoredPaymentMethodRequest.opi`, and read them through `PaymentResponse.opi`, `PaymentDetailsResponse.opi`, and `StoredPaymentMethodResource.opi`. ([#1793](https://github.com/Adyen/adyen-node-api-library/pull/1793))
- Add `CheckoutForwardResponse.accountUpdate` and `.networkToken`, backed by `CheckoutForwardAccountUpdateResult` and `CheckoutForwardNetworkTokenResult`, to expose account-updater outcomes and whether forwarding used a network token. ([#1793](https://github.com/Adyen/adyen-node-api-library/pull/1793))
- Add `CreateCheckoutSessionRequest.payable` and `CreateCheckoutSessionResponse.payable` to control when a shopper can submit a session payment. Set `payable` to `false` while the amount is provisional, then update it to `true` when final; the default is `true`. ([#1793](https://github.com/Adyen/adyen-node-api-library/pull/1793))
- Add `KlarnaNetworkDetails.klarnaNetworkPaymentAccountId` for transactions using a Klarna Network session token. ([#1793](https://github.com/Adyen/adyen-node-api-library/pull/1793))
- Add `LineItem.riskCategory` for Protect custom risk rules. ([#1793](https://github.com/Adyen/adyen-node-api-library/pull/1793))
- Add [`UtilityApi.calculateTax`](https://docs.adyen.com/api-explorer/Checkout/72/post/calculateTax), with `CalculateTaxRequest`, `CalculateTaxResponse`, and tax-calculation models for India LRS Tax Collected at Source. Read the calculated amounts and the returned `taxCalculationToken`. ([#1809](https://github.com/Adyen/adyen-node-api-library/pull/1809))
- Add [`UtilityApi.verifyShopperTaxIdentification`](https://docs.adyen.com/api-explorer/Checkout/72/post/verifyShopperTaxIdentification), with `VerifyShopperTaxIdentificationRequest`, `VerifyShopperTaxIdentificationResponse`, `ShopperTaxIdentification`, and `VerifiedShopperTaxIdentification` for tax-identifier verification and its returned verification token. ([#1809](https://github.com/Adyen/adyen-node-api-library/pull/1809))
- Add `enhancedSchemeData` to `CreateCheckoutSessionRequest` and `CreateCheckoutSessionResponse`. ([#1809](https://github.com/Adyen/adyen-node-api-library/pull/1809))
- Add `KlarnaNetworkDetails.subtype` and `SubtypeEnum.Redirect` / `SubtypeEnum.Sdk` to select redirect or SDK flows. ([#1809](https://github.com/Adyen/adyen-node-api-library/pull/1809))
- Add `AfterpayDetails.TypeEnum.AfterpaytouchUs` (`afterpaytouch_US`) and `StoredPaymentMethodDetails.TypeEnum.Revolutpay` (`revolutpay`), with their payment-method discriminator mappings. ([#1809](https://github.com/Adyen/adyen-node-api-library/pull/1809))
- Add `TokenMandate.previousMandateId` and `.purposeCode` to track replaced UPI mandate identifiers and scheme debit restrictions. ([#1809](https://github.com/Adyen/adyen-node-api-library/pull/1809))

### Configuration Webhooks

- Add [`balancePlatform.balanceAccount.recurringTopUp.created`](https://docs.adyen.com/api-explorer/balanceplatform-webhooks/2/post/balancePlatform.balanceAccount.recurringTopUp.created), [`balancePlatform.balanceAccount.recurringTopUp.deleted`](https://docs.adyen.com/api-explorer/balanceplatform-webhooks/2/post/balancePlatform.balanceAccount.recurringTopUp.deleted), [`balancePlatform.balanceAccount.recurringTopUp.updated`](https://docs.adyen.com/api-explorer/balanceplatform-webhooks/2/post/balancePlatform.balanceAccount.recurringTopUp.updated) events to track recurring top-up configuration changes, with typed parsing through `ConfigurationWebhooksHandler`. ([#1736](https://github.com/Adyen/adyen-node-api-library/pull/1736))
- Add [`balancePlatform.balanceAccountSweepExecution.failed`](https://docs.adyen.com/api-explorer/balanceplatform-webhooks/2/post/balancePlatform.balanceAccountSweepExecution.failed), [`balancePlatform.balanceAccountSweepExecution.skipped`](https://docs.adyen.com/api-explorer/balanceplatform-webhooks/2/post/balancePlatform.balanceAccountSweepExecution.skipped), [`balancePlatform.balanceAccountSweepExecution.succeeded`](https://docs.adyen.com/api-explorer/balanceplatform-webhooks/2/post/balancePlatform.balanceAccountSweepExecution.succeeded) events to track sweep outcomes, failure reasons, and resulting transfer identifiers through `SweepExecutionNotificationRequest`. ([#1736](https://github.com/Adyen/adyen-node-api-library/pull/1736))

### Dispute Webhooks

- Add `DisputeEventNotification.TypeEnum.NotAsDescribed` (`notAsDescribed`) and `.Cancelled` (`cancelled`). ([#1814](https://github.com/Adyen/adyen-node-api-library/pull/1814))

### Legal Entity Management API

- Add `residentialAddressIndicator` to `Organization`, `SoleProprietorship`, `Trust`, and `UnincorporatedPartnership` to identify a registered address as a residence. ([#1806](https://github.com/Adyen/adyen-node-api-library/pull/1806))
- Add `AdyenCapitalCashAdvance` (`adyenCapitalCashAdvance`) and `DirectDebit` (`directDebit`) to `AcceptTermsOfServiceResponse.TypeEnum`, `CalculateTermsOfServiceStatusResponse.TermsOfServiceTypesEnum`, `GetTermsOfServiceDocumentRequest.TypeEnum`, `GetTermsOfServiceDocumentResponse.TypeEnum`, and `TermsOfServiceAcceptanceInfo.TypeEnum`. ([#1806](https://github.com/Adyen/adyen-node-api-library/pull/1806))

### Standard Webhooks

- Add the [`REVERSAL`](https://docs.adyen.com/api-explorer/Webhooks/1/post/REVERSAL) event as `NotificationRequestItem.EventCodeEnum.Reversal` to receive reversal results, including cancellation or refund details in `additionalData`. ([#1813](https://github.com/Adyen/adyen-node-api-library/pull/1813))

### Transaction Webhooks

- Add `transactionWebhooks.IssuedCard.networkVariant` and `NetworkVariantEnum` values `MaestroUs`, `Mastercard`, and `Visa` (`maestro_us`, `mastercard`, and `visa`) to identify the processing network variant. ([#1789](https://github.com/Adyen/adyen-node-api-library/pull/1789))

### Transfer Webhooks

- Add `transferWebhooks.IssuedCard.networkVariant` and `NetworkVariantEnum` values `MaestroUs`, `Mastercard`, and `Visa`; add `ReversalReceived` (`reversalReceived`) to `Modification.StatusEnum`, `TransferData.StatusEnum`, and `TransferEvent.StatusEnum`, `FxSell` / `FxBuy` to `TransferData.TypeEnum`, and `UsAchCorrectionReasonCode` to `NetworkReason.NamespaceEnum`. ([#1788](https://github.com/Adyen/adyen-node-api-library/pull/1788))
- Add `transferWebhooks.TransferData.CategoryEnum.Interest` (`interest`) and `TypeEnum.InterestPayout` (`interestPayout`) for business-account interest settlements. ([#1818](https://github.com/Adyen/adyen-node-api-library/pull/1818))

### Transfers API

- Add `transfers.IssuedCard.networkVariant` and `NetworkVariantEnum` values `MaestroUs`, `Mastercard`, and `Visa`; add `ReversalReceived` (`reversalReceived`) to `Modification.StatusEnum`, `Transfer.StatusEnum`, `TransferData.StatusEnum`, and `TransferEvent.StatusEnum`, `FxSell` / `FxBuy` to `Transfer.TypeEnum` and `TransferData.TypeEnum`, and `UsAchCorrectionReasonCode` to `NetworkReason.NamespaceEnum`. ([#1790](https://github.com/Adyen/adyen-node-api-library/pull/1790))
- Add `Interest` (`interest`) to `Transfer.CategoryEnum` and `TransferData.CategoryEnum`, and `InterestPayout` (`interestPayout`) to both models’ `TypeEnum` for business-account interest settlements. ([#1819](https://github.com/Adyen/adyen-node-api-library/pull/1819))

## Fixes ⛑️
<a id="fixes"></a>

### Legal Entity Management API

- Resolve bank-account identification variants using the `type` discriminator by adding `BankAccountInfoAccountIdentificationClass.mapping`, so serialization and deserialization select the correct country-specific or IBAN model. ([#1806](https://github.com/Adyen/adyen-node-api-library/pull/1806))

### Other

- Decode HTTP response streams as UTF-8 across chunk boundaries in `HttpURLConnectionClient`, preserving non-ASCII characters in successful responses, error bodies, and API error messages. Fix issue [#1807](https://github.com/Adyen/adyen-node-api-library/issues/1807). ([#1808](https://github.com/Adyen/adyen-node-api-library/pull/1808))

## Contributor Notes 🔧
<a id="contributor-notes"></a>

- Update the development dependency lockfile from `fast-uri` 3.1.6 to 3.1.8. ([#1802](https://github.com/Adyen/adyen-node-api-library/pull/1802))
- Update the development dependency lockfile from `handlebars` 4.7.9 to 4.7.10. ([#1803](https://github.com/Adyen/adyen-node-api-library/pull/1803))
- Override `@istanbuljs/load-nyc-config` to use `js-yaml` `^4.3.2`, removing the obsolete YAML v3 dependency chain and its `sprintf-js` dependency from the lockfile. Runtime and optional dependency declarations remain unchanged. ([#1804](https://github.com/Adyen/adyen-node-api-library/pull/1804))
- Update the development dependency lockfile from `brace-expansion` 1.1.18 to 1.1.21. ([#1805](https://github.com/Adyen/adyen-node-api-library/pull/1805))

## Other Changes 🖇️
<a id="other-changes"></a>

### Legal Entity Management API

- Clarify server-side name and address validation requirements in `Name`, `Address`, `Organization`, `SoleProprietorship`, `Trust`, and `UnincorporatedPartnership` documentation; these generated comments do not add client-side validation. ([#1806](https://github.com/Adyen/adyen-node-api-library/pull/1806))

### Other

- Expose JSDoc for `Config.region`, `liveEndpointUrlPrefix`, and `enable308Redirect` in published type declarations and IDE help, including the LIVE Terminal API region requirement. ([#1815](https://github.com/Adyen/adyen-node-api-library/pull/1815))

## PRs 📋️
<a id="prs"></a>

- [configurationwebhooks] Code generation: update services and models by [@AdyenAutomationBot](https://github.com/AdyenAutomationBot) in [#1736](https://github.com/Adyen/adyen-node-api-library/pull/1736)
- [managementwebhooks] Code generation: update services and models by [@AdyenAutomationBot](https://github.com/AdyenAutomationBot) in [#1787](https://github.com/Adyen/adyen-node-api-library/pull/1787)
- [transferwebhooks] Code generation: update services and models by [@AdyenAutomationBot](https://github.com/AdyenAutomationBot) in [#1788](https://github.com/Adyen/adyen-node-api-library/pull/1788)
- [transactionwebhooks] Code generation: update services and models by [@AdyenAutomationBot](https://github.com/AdyenAutomationBot) in [#1789](https://github.com/Adyen/adyen-node-api-library/pull/1789)
- [transfers] Code generation: update services and models by [@AdyenAutomationBot](https://github.com/AdyenAutomationBot) in [#1790](https://github.com/Adyen/adyen-node-api-library/pull/1790)
- [checkout] Code generation: update services and models by [@AdyenAutomationBot](https://github.com/AdyenAutomationBot) in [#1793](https://github.com/Adyen/adyen-node-api-library/pull/1793)
- [sessionauthentication] Code generation: update services and models by [@AdyenAutomationBot](https://github.com/AdyenAutomationBot) in [#1794](https://github.com/Adyen/adyen-node-api-library/pull/1794)
- fix: validate Terminal Cloud API endpoint configuration by [@cobanfurkanx](https://github.com/cobanfurkanx) in [#1796](https://github.com/Adyen/adyen-node-api-library/pull/1796)
- Unit test for checkout PR - 1793 by [@poojah-adyen](https://github.com/poojah-adyen) in [#1801](https://github.com/Adyen/adyen-node-api-library/pull/1801)
- Bump fast-uri from 3.1.6 to 3.1.8 by [@dependabot[bot]](https://github.com/dependabot[bot]) in [#1802](https://github.com/Adyen/adyen-node-api-library/pull/1802)
- Bump handlebars from 4.7.9 to 4.7.10 by [@dependabot[bot]](https://github.com/dependabot[bot]) in [#1803](https://github.com/Adyen/adyen-node-api-library/pull/1803)
- Fix vulnerable sprintf-js development dependency by [@gcatanese](https://github.com/gcatanese) in [#1804](https://github.com/Adyen/adyen-node-api-library/pull/1804)
- Bump brace-expansion from 1.1.18 to 1.1.21 by [@dependabot[bot]](https://github.com/dependabot[bot]) in [#1805](https://github.com/Adyen/adyen-node-api-library/pull/1805)
- [legalentitymanagement] Code generation: update services and models by [@AdyenAutomationBot](https://github.com/AdyenAutomationBot) in [#1806](https://github.com/Adyen/adyen-node-api-library/pull/1806)
- fix: decode response bodies as UTF-8 across chunk boundaries by [@ujjawal-yadav](https://github.com/ujjawal-yadav) in [#1808](https://github.com/Adyen/adyen-node-api-library/pull/1808)
- [checkout] Code generation: update services and models by [@AdyenAutomationBot](https://github.com/AdyenAutomationBot) in [#1809](https://github.com/Adyen/adyen-node-api-library/pull/1809)
- [transferwebhooks] Code generation: update services and models by [@AdyenAutomationBot](https://github.com/AdyenAutomationBot) in [#1810](https://github.com/Adyen/adyen-node-api-library/pull/1810)
- [acswebhooks] Code generation: update services and models by [@AdyenAutomationBot](https://github.com/AdyenAutomationBot) in [#1811](https://github.com/Adyen/adyen-node-api-library/pull/1811)
- [transfers] Code generation: update services and models by [@AdyenAutomationBot](https://github.com/AdyenAutomationBot) in [#1812](https://github.com/Adyen/adyen-node-api-library/pull/1812)
- feat: add REVERSAL webhook event code by [@ashwaniarya-adyen](https://github.com/ashwaniarya-adyen) in [#1813](https://github.com/Adyen/adyen-node-api-library/pull/1813)
- [disputewebhooks] Code generation: update services and models by [@AdyenAutomationBot](https://github.com/AdyenAutomationBot) in [#1814](https://github.com/Adyen/adyen-node-api-library/pull/1814)
- docs(config): surface field documentation in type declarations by [@ashwaniarya-adyen](https://github.com/ashwaniarya-adyen) in [#1815](https://github.com/Adyen/adyen-node-api-library/pull/1815)
- fix(hmac): reject malformed HMAC keys and compare signatures exactly by [@ratomirjovanovic](https://github.com/ratomirjovanovic) in [#1817](https://github.com/Adyen/adyen-node-api-library/pull/1817)
- [transferwebhooks] Code generation: update services and models by [@AdyenAutomationBot](https://github.com/AdyenAutomationBot) in [#1818](https://github.com/Adyen/adyen-node-api-library/pull/1818)
- [transfers] Code generation: update services and models by [@AdyenAutomationBot](https://github.com/AdyenAutomationBot) in [#1819](https://github.com/Adyen/adyen-node-api-library/pull/1819)

## Contributors
<a id="contributors"></a>

- [@AdyenAutomationBot](https://github.com/AdyenAutomationBot)
- [@ashwaniarya-adyen](https://github.com/ashwaniarya-adyen)
- [@cobanfurkanx](https://github.com/cobanfurkanx)
- [@dependabot[bot]](https://github.com/dependabot[bot])
- [@gcatanese](https://github.com/gcatanese)
- [@poojah-adyen](https://github.com/poojah-adyen)
- [@ratomirjovanovic](https://github.com/ratomirjovanovic)
- [@ujjawal-yadav](https://github.com/ujjawal-yadav)

**Full Changelog**: https://github.com/Adyen/adyen-node-api-library/compare/v32.2.0...HEAD
