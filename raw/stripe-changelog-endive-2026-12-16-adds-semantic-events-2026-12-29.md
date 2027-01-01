<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/adds-semantic-events -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds semantic events

## What’s new

Adds over 100 semantic thin [v2 Events](https://docs.stripe.com/api/v2/core/events.md?api-version=2026-12-16.endive). These events are documented and available in official Stripe SDKs.

Semantic events represent specific milestones on a resource, replacing the need to subscribe to broad `*.updated` events and filter for relevant changes.

All events are delivered through [event destinations](https://docs.stripe.com/event-destinations/overview.md).

## Impact

If your integration subscribes to broad `*.updated` events and filters for specific changes, you can [subscribe to semantic events](https://docs.stripe.com/webhooks/migrate-snapshot-to-thin-events.md) instead to receive notifications for specific business milestones. For example, you can listen for `v1.customer.subscription.past_due` or `v1.account.requirements_changed` directly. Typed event classes for all promoted events are available in the latest versions of the official Stripe SDKs.

## Changes

#### REST API

|  | Change | Event types |
| --- | --- | --- |
| `V1AccountBusinessTypeChangedEvent`, `V1AccountDetailsSubmittedEvent`, `V1AccountRequirementsChangedEvent`, `V1AccountTosAcceptanceChangedEvent` | Added | `Account` |
| `V1AccountExternalAccountDefaultForCurrencyChangedEvent`, `V1AccountExternalAccountErroredEvent`, `V1AccountExternalAccountPayoutMethodAddedEvent`, `V1AccountExternalAccountPayoutMethodRemovedEvent`, `V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent`, `V1AccountExternalAccountVerificationFailedEvent`, `V1CustomerSourceErroredEvent`, `V1CustomerSourceExpirationChangedEvent`, `V1CustomerSourceTokenizedAccountNumberDeactivatedEvent`, `V1CustomerSourceValidatedEvent`, `V1CustomerSourceVerificationFailedEvent`, `V1CustomerSourceVerifiedEvent`, `V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent`, `V1PaymentAttemptRecordEntryAuthenticatedEvent`, `V1PaymentAttemptRecordEntryAuthorizedEvent`, `V1PaymentAttemptRecordEntryCanceledEvent`, `V1PaymentAttemptRecordEntryCaptureInitiatedEvent`, `V1PaymentAttemptRecordEntryCaptureSettledEvent`, `V1PaymentAttemptRecordEntryFailedEvent`, `V1PaymentAttemptRecordEntryGuaranteedEvent`, `V1PaymentAttemptRecordEntryInitiatedEvent`, `V1PaymentAttemptRecordEntryRefundFailedEvent`, `V1PaymentAttemptRecordEntryRefundInitiatedEvent`, `V1PaymentAttemptRecordEntryRefundedEvent`, `V1ReserveHoldReleaseScheduleChangedEvent`, `V1ReservePlanPercentChangedEvent`, `V1SourceMandateNotificationPendingEvent`, `V1SourceMandateNotificationSubmittedEvent`, `V1SourceTransactionFailedEvent`, `V1SourceTransactionPendingEvent`, `V1SourceTransactionSucceededEvent` | Added | `` |
| `V1BillingCreditGrantExpiresAtChangedEvent`, `V1BillingCreditGrantVoidedEvent` | Added | `Billing.CreditGrant` |
| `V1BillingPortalConfigurationDeactivatedEvent`, `V1BillingPortalConfigurationFeaturesChangedEvent`, `V1BillingPortalConfigurationReactivatedEvent` | Added | `BillingPortal.Configuration` |
| `V1CapabilityActiveEvent`, `V1CapabilityInactiveEvent`, `V1CapabilityRequirementsChangedEvent`, `V1CapabilityUnrequestedEvent` | Added | `Capability` |
| `V1ChargeBalanceTransactionCreatedEvent`, `V1ChargeDisputedEvent`, `V1ChargeFraudDetailsUpdatedEvent`, `V1ChargeReauthorizationFailedEvent`, `V1ChargeReauthorizationSucceededEvent` | Added | `Charge` |
| `V1ChargeDisputeAppealNeedsResponseEvent`, `V1ChargeDisputeAppealUnderReviewEvent`, `V1ChargeDisputeEnhancedEligibilityChangedEvent`, `V1ChargeDisputeEvidenceDueByChangedEvent`, `V1ChargeDisputeLostEvent`, `V1ChargeDisputeNeedsResponseEvent`, `V1ChargeDisputePreventedEvent`, `V1ChargeDisputeSmartDisputesAvailableEvent`, `V1ChargeDisputeSmartDisputesRequiresEvidenceEvent`, `V1ChargeDisputeSmartDisputesUnavailableEvent`, `V1ChargeDisputeUnderReviewEvent`, `V1ChargeDisputeWarningClosedEvent`, `V1ChargeDisputeWarningNeedsResponseEvent`, `V1ChargeDisputeWarningUnderReviewEvent`, `V1ChargeDisputeWonEvent` | Added | `Dispute` |
| `V1CheckoutSessionCreatedEvent` | Added | `Checkout.Session` |
| `V1CustomerAddressChangedEvent`, `V1CustomerDefaultSourceChangedEvent`, `V1CustomerDelinquentEvent`, `V1CustomerInvoiceSettingsChangedEvent`, `V1CustomerNoLongerDelinquentEvent`, `V1CustomerNoLongerTaxExemptEvent`, `V1CustomerTaxExemptEvent`, `V1CustomerTaxExemptReverseEvent` | Added | `Customer` |
| `V1CustomerSubscriptionTrialEndChangedEvent` | Added | `Subscription` |
| `V1CustomerTaxIdUnavailableEvent`, `V1CustomerTaxIdUnverifiedEvent`, `V1CustomerTaxIdVerifiedEvent` | Added | `TaxId` |
| `V1IssuingAuthorizationClosedEvent`, `V1IssuingAuthorizationExpiredEvent`, `V1IssuingAuthorizationReversedEvent` | Added | `Issuing.Authorization` |
| `V1IssuingCardActivatedEvent`, `V1IssuingCardCanceledEvent`, `V1IssuingCardCardDeliveredEvent`, `V1IssuingCardCardDeliveryFailedEvent`, `V1IssuingCardCardReturnedEvent`, `V1IssuingCardCardShippedEvent`, `V1IssuingCardDeactivatedEvent`, `V1IssuingCardOfflinePinActiveEvent`, `V1IssuingCardOfflinePinBlockedEvent`, `V1IssuingCardOfflinePinUpdatingEvent`, `V1IssuingCardOnlinePinActiveEvent`, `V1IssuingCardOnlinePinBlockedEvent`, `V1IssuingCardReplacedEvent` | Added | `Issuing.Card` |
| `V1IssuingCardholderActivatedEvent`, `V1IssuingCardholderBillingAddressChangedEvent`, `V1IssuingCardholderBlockedEvent`, `V1IssuingCardholderDeactivatedEvent`, `V1IssuingCardholderRequirementsChangedEvent`, `V1IssuingCardholderSpendingControlsChangedEvent` | Added | `Issuing.Cardholder` |
| `V1IssuingDisputeExpiredEvent`, `V1IssuingDisputeLostEvent`, `V1IssuingDisputeWonEvent` | Added | `Issuing.Dispute` |
| `V1IssuingPersonalizationDesignCreatedEvent` | Added | `Issuing.PersonalizationDesign` |
| `V1IssuingTokenActivatedEvent`, `V1IssuingTokenDeletedEvent`, `V1IssuingTokenMigratedEvent`, `V1IssuingTokenSuspendedEvent` | Added | `Issuing.Token` |
| `V1IssuingTransactionDisputeLinkedEvent` | Added | `Issuing.Transaction` |
| `V1MandateActiveEvent`, `V1MandateInactiveEvent`, `V1MandatePendingEvent` | Added | `Mandate` |
| `V1PaymentIntentRequiresCaptureEvent`, `V1PaymentIntentRequiresReauthorizationEvent` | Added | `PaymentIntent` |
| `V1PaymentLinkActivatedEvent`, `V1PaymentLinkDeactivatedEvent` | Added | `PaymentLink` |
| `V1PaymentMethodAllowRedisplayChangedEvent`, `V1PaymentMethodCreatedEvent` | Added | `PaymentMethod` |
| `V1PayoutInTransitEvent` | Added | `Payout` |
| `V1PersonAddressChangedEvent`, `V1PersonIdNumberChangedEvent`, `V1PersonRelationshipChangedEvent`, `V1PersonRequirementsChangedEvent` | Added | `Person` |
| `V1RadarEarlyFraudWarningActionableChangedEvent` | Added | `Radar.EarlyFraudWarning` |
| `V1RefundCanceledEvent`, `V1RefundPendingEvent`, `V1RefundRequiresActionEvent`, `V1RefundSucceededEvent` | Added | `Refund` |
| `V1ReportingReportTypeDataAvailableEvent` | Added | `Reporting.ReportType` |
| `V1ReviewApprovedEvent` | Added | `Review` |
| `V1SetupIntentProcessingEvent`, `V1SetupIntentRequiresConfirmationEvent`, `V1SetupIntentRequiresPaymentMethodEvent` | Added | `SetupIntent` |
| `V1SourceConsumedEvent`, `V1SourceMandateRevokedEvent`, `V1SourcePendingEvent` | Added | `Source` |
| `V1SubscriptionSchedulePhaseStartedEvent` | Added | `SubscriptionSchedule` |
| `V1TaxSettingsActiveEvent`, `V1TaxSettingsPendingEvent` | Added | `Tax.Settings` |
| `V1TaxRateActivatedEvent`, `V1TaxRateDeactivatedEvent` | Added | `TaxRate` |
| `V1TreasuryReceivedDebitFailedEvent`, `V1TreasuryReceivedDebitSucceededEvent` | Added | `Treasury.ReceivedDebit` |

#### Ruby

|  | Change | Event types |
| --- | --- | --- |
| `V1AccountBusinessTypeChangedEvent`, `V1AccountDetailsSubmittedEvent`, `V1AccountRequirementsChangedEvent`, `V1AccountTosAcceptanceChangedEvent` | Added | `Account` |
| `V1AccountExternalAccountDefaultForCurrencyChangedEvent`, `V1AccountExternalAccountErroredEvent`, `V1AccountExternalAccountPayoutMethodAddedEvent`, `V1AccountExternalAccountPayoutMethodRemovedEvent`, `V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent`, `V1AccountExternalAccountVerificationFailedEvent`, `V1CustomerSourceErroredEvent`, `V1CustomerSourceExpirationChangedEvent`, `V1CustomerSourceTokenizedAccountNumberDeactivatedEvent`, `V1CustomerSourceValidatedEvent`, `V1CustomerSourceVerificationFailedEvent`, `V1CustomerSourceVerifiedEvent`, `V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent`, `V1PaymentAttemptRecordEntryAuthenticatedEvent`, `V1PaymentAttemptRecordEntryAuthorizedEvent`, `V1PaymentAttemptRecordEntryCanceledEvent`, `V1PaymentAttemptRecordEntryCaptureInitiatedEvent`, `V1PaymentAttemptRecordEntryCaptureSettledEvent`, `V1PaymentAttemptRecordEntryFailedEvent`, `V1PaymentAttemptRecordEntryGuaranteedEvent`, `V1PaymentAttemptRecordEntryInitiatedEvent`, `V1PaymentAttemptRecordEntryRefundFailedEvent`, `V1PaymentAttemptRecordEntryRefundInitiatedEvent`, `V1PaymentAttemptRecordEntryRefundedEvent`, `V1ReserveHoldReleaseScheduleChangedEvent`, `V1ReservePlanPercentChangedEvent`, `V1SourceMandateNotificationPendingEvent`, `V1SourceMandateNotificationSubmittedEvent`, `V1SourceTransactionFailedEvent`, `V1SourceTransactionPendingEvent`, `V1SourceTransactionSucceededEvent` | Added | `` |
| `V1BillingCreditGrantExpiresAtChangedEvent`, `V1BillingCreditGrantVoidedEvent` | Added | `Billing::CreditGrant` |
| `V1BillingPortalConfigurationDeactivatedEvent`, `V1BillingPortalConfigurationFeaturesChangedEvent`, `V1BillingPortalConfigurationReactivatedEvent` | Added | `BillingPortal::Configuration` |
| `V1CapabilityActiveEvent`, `V1CapabilityInactiveEvent`, `V1CapabilityRequirementsChangedEvent`, `V1CapabilityUnrequestedEvent` | Added | `Capability` |
| `V1ChargeBalanceTransactionCreatedEvent`, `V1ChargeDisputedEvent`, `V1ChargeFraudDetailsUpdatedEvent`, `V1ChargeReauthorizationFailedEvent`, `V1ChargeReauthorizationSucceededEvent` | Added | `Charge` |
| `V1ChargeDisputeAppealNeedsResponseEvent`, `V1ChargeDisputeAppealUnderReviewEvent`, `V1ChargeDisputeEnhancedEligibilityChangedEvent`, `V1ChargeDisputeEvidenceDueByChangedEvent`, `V1ChargeDisputeLostEvent`, `V1ChargeDisputeNeedsResponseEvent`, `V1ChargeDisputePreventedEvent`, `V1ChargeDisputeSmartDisputesAvailableEvent`, `V1ChargeDisputeSmartDisputesRequiresEvidenceEvent`, `V1ChargeDisputeSmartDisputesUnavailableEvent`, `V1ChargeDisputeUnderReviewEvent`, `V1ChargeDisputeWarningClosedEvent`, `V1ChargeDisputeWarningNeedsResponseEvent`, `V1ChargeDisputeWarningUnderReviewEvent`, `V1ChargeDisputeWonEvent` | Added | `Dispute` |
| `V1CheckoutSessionCreatedEvent` | Added | `Checkout::Session` |
| `V1CustomerAddressChangedEvent`, `V1CustomerDefaultSourceChangedEvent`, `V1CustomerDelinquentEvent`, `V1CustomerInvoiceSettingsChangedEvent`, `V1CustomerNoLongerDelinquentEvent`, `V1CustomerNoLongerTaxExemptEvent`, `V1CustomerTaxExemptEvent`, `V1CustomerTaxExemptReverseEvent` | Added | `Customer` |
| `V1CustomerSubscriptionTrialEndChangedEvent` | Added | `Subscription` |
| `V1CustomerTaxIdUnavailableEvent`, `V1CustomerTaxIdUnverifiedEvent`, `V1CustomerTaxIdVerifiedEvent` | Added | `TaxId` |
| `V1IssuingAuthorizationClosedEvent`, `V1IssuingAuthorizationExpiredEvent`, `V1IssuingAuthorizationReversedEvent` | Added | `Issuing::Authorization` |
| `V1IssuingCardActivatedEvent`, `V1IssuingCardCanceledEvent`, `V1IssuingCardCardDeliveredEvent`, `V1IssuingCardCardDeliveryFailedEvent`, `V1IssuingCardCardReturnedEvent`, `V1IssuingCardCardShippedEvent`, `V1IssuingCardDeactivatedEvent`, `V1IssuingCardOfflinePinActiveEvent`, `V1IssuingCardOfflinePinBlockedEvent`, `V1IssuingCardOfflinePinUpdatingEvent`, `V1IssuingCardOnlinePinActiveEvent`, `V1IssuingCardOnlinePinBlockedEvent`, `V1IssuingCardReplacedEvent` | Added | `Issuing::Card` |
| `V1IssuingCardholderActivatedEvent`, `V1IssuingCardholderBillingAddressChangedEvent`, `V1IssuingCardholderBlockedEvent`, `V1IssuingCardholderDeactivatedEvent`, `V1IssuingCardholderRequirementsChangedEvent`, `V1IssuingCardholderSpendingControlsChangedEvent` | Added | `Issuing::Cardholder` |
| `V1IssuingDisputeExpiredEvent`, `V1IssuingDisputeLostEvent`, `V1IssuingDisputeWonEvent` | Added | `Issuing::Dispute` |
| `V1IssuingPersonalizationDesignCreatedEvent` | Added | `Issuing::PersonalizationDesign` |
| `V1IssuingTokenActivatedEvent`, `V1IssuingTokenDeletedEvent`, `V1IssuingTokenMigratedEvent`, `V1IssuingTokenSuspendedEvent` | Added | `Issuing::Token` |
| `V1IssuingTransactionDisputeLinkedEvent` | Added | `Issuing::Transaction` |
| `V1MandateActiveEvent`, `V1MandateInactiveEvent`, `V1MandatePendingEvent` | Added | `Mandate` |
| `V1PaymentIntentRequiresCaptureEvent`, `V1PaymentIntentRequiresReauthorizationEvent` | Added | `PaymentIntent` |
| `V1PaymentLinkActivatedEvent`, `V1PaymentLinkDeactivatedEvent` | Added | `PaymentLink` |
| `V1PaymentMethodAllowRedisplayChangedEvent`, `V1PaymentMethodCreatedEvent` | Added | `PaymentMethod` |
| `V1PayoutInTransitEvent` | Added | `Payout` |
| `V1PersonAddressChangedEvent`, `V1PersonIdNumberChangedEvent`, `V1PersonRelationshipChangedEvent`, `V1PersonRequirementsChangedEvent` | Added | `Person` |
| `V1RadarEarlyFraudWarningActionableChangedEvent` | Added | `Radar::EarlyFraudWarning` |
| `V1RefundCanceledEvent`, `V1RefundPendingEvent`, `V1RefundRequiresActionEvent`, `V1RefundSucceededEvent` | Added | `Refund` |
| `V1ReportingReportTypeDataAvailableEvent` | Added | `Reporting::ReportType` |
| `V1ReviewApprovedEvent` | Added | `Review` |
| `V1SetupIntentProcessingEvent`, `V1SetupIntentRequiresConfirmationEvent`, `V1SetupIntentRequiresPaymentMethodEvent` | Added | `SetupIntent` |
| `V1SourceConsumedEvent`, `V1SourceMandateRevokedEvent`, `V1SourcePendingEvent` | Added | `Source` |
| `V1SubscriptionSchedulePhaseStartedEvent` | Added | `SubscriptionSchedule` |
| `V1TaxSettingsActiveEvent`, `V1TaxSettingsPendingEvent` | Added | `Tax::Settings` |
| `V1TaxRateActivatedEvent`, `V1TaxRateDeactivatedEvent` | Added | `TaxRate` |
| `V1TreasuryReceivedDebitFailedEvent`, `V1TreasuryReceivedDebitSucceededEvent` | Added | `Treasury::ReceivedDebit` |

#### Python

|  | Change | Event types |
| --- | --- | --- |
| `V1AccountBusinessTypeChangedEvent`, `V1AccountDetailsSubmittedEvent`, `V1AccountRequirementsChangedEvent`, `V1AccountTosAcceptanceChangedEvent` | Added | `Account` |
| `V1AccountExternalAccountDefaultForCurrencyChangedEvent`, `V1AccountExternalAccountErroredEvent`, `V1AccountExternalAccountPayoutMethodAddedEvent`, `V1AccountExternalAccountPayoutMethodRemovedEvent`, `V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent`, `V1AccountExternalAccountVerificationFailedEvent`, `V1CustomerSourceErroredEvent`, `V1CustomerSourceExpirationChangedEvent`, `V1CustomerSourceTokenizedAccountNumberDeactivatedEvent`, `V1CustomerSourceValidatedEvent`, `V1CustomerSourceVerificationFailedEvent`, `V1CustomerSourceVerifiedEvent`, `V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent`, `V1PaymentAttemptRecordEntryAuthenticatedEvent`, `V1PaymentAttemptRecordEntryAuthorizedEvent`, `V1PaymentAttemptRecordEntryCanceledEvent`, `V1PaymentAttemptRecordEntryCaptureInitiatedEvent`, `V1PaymentAttemptRecordEntryCaptureSettledEvent`, `V1PaymentAttemptRecordEntryFailedEvent`, `V1PaymentAttemptRecordEntryGuaranteedEvent`, `V1PaymentAttemptRecordEntryInitiatedEvent`, `V1PaymentAttemptRecordEntryRefundFailedEvent`, `V1PaymentAttemptRecordEntryRefundInitiatedEvent`, `V1PaymentAttemptRecordEntryRefundedEvent`, `V1ReserveHoldReleaseScheduleChangedEvent`, `V1ReservePlanPercentChangedEvent`, `V1SourceMandateNotificationPendingEvent`, `V1SourceMandateNotificationSubmittedEvent`, `V1SourceTransactionFailedEvent`, `V1SourceTransactionPendingEvent`, `V1SourceTransactionSucceededEvent` | Added | `` |
| `V1BillingCreditGrantExpiresAtChangedEvent`, `V1BillingCreditGrantVoidedEvent` | Added | `billing.CreditGrant` |
| `V1BillingPortalConfigurationDeactivatedEvent`, `V1BillingPortalConfigurationFeaturesChangedEvent`, `V1BillingPortalConfigurationReactivatedEvent` | Added | `billing_portal.Configuration` |
| `V1CapabilityActiveEvent`, `V1CapabilityInactiveEvent`, `V1CapabilityRequirementsChangedEvent`, `V1CapabilityUnrequestedEvent` | Added | `Capability` |
| `V1ChargeBalanceTransactionCreatedEvent`, `V1ChargeDisputedEvent`, `V1ChargeFraudDetailsUpdatedEvent`, `V1ChargeReauthorizationFailedEvent`, `V1ChargeReauthorizationSucceededEvent` | Added | `Charge` |
| `V1ChargeDisputeAppealNeedsResponseEvent`, `V1ChargeDisputeAppealUnderReviewEvent`, `V1ChargeDisputeEnhancedEligibilityChangedEvent`, `V1ChargeDisputeEvidenceDueByChangedEvent`, `V1ChargeDisputeLostEvent`, `V1ChargeDisputeNeedsResponseEvent`, `V1ChargeDisputePreventedEvent`, `V1ChargeDisputeSmartDisputesAvailableEvent`, `V1ChargeDisputeSmartDisputesRequiresEvidenceEvent`, `V1ChargeDisputeSmartDisputesUnavailableEvent`, `V1ChargeDisputeUnderReviewEvent`, `V1ChargeDisputeWarningClosedEvent`, `V1ChargeDisputeWarningNeedsResponseEvent`, `V1ChargeDisputeWarningUnderReviewEvent`, `V1ChargeDisputeWonEvent` | Added | `Dispute` |
| `V1CheckoutSessionCreatedEvent` | Added | `checkout.Session` |
| `V1CustomerAddressChangedEvent`, `V1CustomerDefaultSourceChangedEvent`, `V1CustomerDelinquentEvent`, `V1CustomerInvoiceSettingsChangedEvent`, `V1CustomerNoLongerDelinquentEvent`, `V1CustomerNoLongerTaxExemptEvent`, `V1CustomerTaxExemptEvent`, `V1CustomerTaxExemptReverseEvent` | Added | `Customer` |
| `V1CustomerSubscriptionTrialEndChangedEvent` | Added | `Subscription` |
| `V1CustomerTaxIdUnavailableEvent`, `V1CustomerTaxIdUnverifiedEvent`, `V1CustomerTaxIdVerifiedEvent` | Added | `TaxId` |
| `V1IssuingAuthorizationClosedEvent`, `V1IssuingAuthorizationExpiredEvent`, `V1IssuingAuthorizationReversedEvent` | Added | `issuing.Authorization` |
| `V1IssuingCardActivatedEvent`, `V1IssuingCardCanceledEvent`, `V1IssuingCardCardDeliveredEvent`, `V1IssuingCardCardDeliveryFailedEvent`, `V1IssuingCardCardReturnedEvent`, `V1IssuingCardCardShippedEvent`, `V1IssuingCardDeactivatedEvent`, `V1IssuingCardOfflinePinActiveEvent`, `V1IssuingCardOfflinePinBlockedEvent`, `V1IssuingCardOfflinePinUpdatingEvent`, `V1IssuingCardOnlinePinActiveEvent`, `V1IssuingCardOnlinePinBlockedEvent`, `V1IssuingCardReplacedEvent` | Added | `issuing.Card` |
| `V1IssuingCardholderActivatedEvent`, `V1IssuingCardholderBillingAddressChangedEvent`, `V1IssuingCardholderBlockedEvent`, `V1IssuingCardholderDeactivatedEvent`, `V1IssuingCardholderRequirementsChangedEvent`, `V1IssuingCardholderSpendingControlsChangedEvent` | Added | `issuing.Cardholder` |
| `V1IssuingDisputeExpiredEvent`, `V1IssuingDisputeLostEvent`, `V1IssuingDisputeWonEvent` | Added | `issuing.Dispute` |
| `V1IssuingPersonalizationDesignCreatedEvent` | Added | `issuing.PersonalizationDesign` |
| `V1IssuingTokenActivatedEvent`, `V1IssuingTokenDeletedEvent`, `V1IssuingTokenMigratedEvent`, `V1IssuingTokenSuspendedEvent` | Added | `issuing.Token` |
| `V1IssuingTransactionDisputeLinkedEvent` | Added | `issuing.Transaction` |
| `V1MandateActiveEvent`, `V1MandateInactiveEvent`, `V1MandatePendingEvent` | Added | `Mandate` |
| `V1PaymentIntentRequiresCaptureEvent`, `V1PaymentIntentRequiresReauthorizationEvent` | Added | `PaymentIntent` |
| `V1PaymentLinkActivatedEvent`, `V1PaymentLinkDeactivatedEvent` | Added | `PaymentLink` |
| `V1PaymentMethodAllowRedisplayChangedEvent`, `V1PaymentMethodCreatedEvent` | Added | `PaymentMethod` |
| `V1PayoutInTransitEvent` | Added | `Payout` |
| `V1PersonAddressChangedEvent`, `V1PersonIdNumberChangedEvent`, `V1PersonRelationshipChangedEvent`, `V1PersonRequirementsChangedEvent` | Added | `Person` |
| `V1RadarEarlyFraudWarningActionableChangedEvent` | Added | `radar.EarlyFraudWarning` |
| `V1RefundCanceledEvent`, `V1RefundPendingEvent`, `V1RefundRequiresActionEvent`, `V1RefundSucceededEvent` | Added | `Refund` |
| `V1ReportingReportTypeDataAvailableEvent` | Added | `reporting.ReportType` |
| `V1ReviewApprovedEvent` | Added | `Review` |
| `V1SetupIntentProcessingEvent`, `V1SetupIntentRequiresConfirmationEvent`, `V1SetupIntentRequiresPaymentMethodEvent` | Added | `SetupIntent` |
| `V1SourceConsumedEvent`, `V1SourceMandateRevokedEvent`, `V1SourcePendingEvent` | Added | `Source` |
| `V1SubscriptionSchedulePhaseStartedEvent` | Added | `SubscriptionSchedule` |
| `V1TaxSettingsActiveEvent`, `V1TaxSettingsPendingEvent` | Added | `tax.Settings` |
| `V1TaxRateActivatedEvent`, `V1TaxRateDeactivatedEvent` | Added | `TaxRate` |
| `V1TreasuryReceivedDebitFailedEvent`, `V1TreasuryReceivedDebitSucceededEvent` | Added | `treasury.ReceivedDebit` |

#### PHP

|  | Change | Event types |
| --- | --- | --- |
| `V1AccountBusinessTypeChangedEvent`, `V1AccountDetailsSubmittedEvent`, `V1AccountRequirementsChangedEvent`, `V1AccountTosAcceptanceChangedEvent` | Added | `Account` |
| `V1AccountExternalAccountDefaultForCurrencyChangedEvent`, `V1AccountExternalAccountErroredEvent`, `V1AccountExternalAccountPayoutMethodAddedEvent`, `V1AccountExternalAccountPayoutMethodRemovedEvent`, `V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent`, `V1AccountExternalAccountVerificationFailedEvent`, `V1CustomerSourceErroredEvent`, `V1CustomerSourceExpirationChangedEvent`, `V1CustomerSourceTokenizedAccountNumberDeactivatedEvent`, `V1CustomerSourceValidatedEvent`, `V1CustomerSourceVerificationFailedEvent`, `V1CustomerSourceVerifiedEvent`, `V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent`, `V1PaymentAttemptRecordEntryAuthenticatedEvent`, `V1PaymentAttemptRecordEntryAuthorizedEvent`, `V1PaymentAttemptRecordEntryCanceledEvent`, `V1PaymentAttemptRecordEntryCaptureInitiatedEvent`, `V1PaymentAttemptRecordEntryCaptureSettledEvent`, `V1PaymentAttemptRecordEntryFailedEvent`, `V1PaymentAttemptRecordEntryGuaranteedEvent`, `V1PaymentAttemptRecordEntryInitiatedEvent`, `V1PaymentAttemptRecordEntryRefundFailedEvent`, `V1PaymentAttemptRecordEntryRefundInitiatedEvent`, `V1PaymentAttemptRecordEntryRefundedEvent`, `V1ReserveHoldReleaseScheduleChangedEvent`, `V1ReservePlanPercentChangedEvent`, `V1SourceMandateNotificationPendingEvent`, `V1SourceMandateNotificationSubmittedEvent`, `V1SourceTransactionFailedEvent`, `V1SourceTransactionPendingEvent`, `V1SourceTransactionSucceededEvent` | Added | `` |
| `V1BillingCreditGrantExpiresAtChangedEvent`, `V1BillingCreditGrantVoidedEvent` | Added | `Billing.CreditGrant` |
| `V1BillingPortalConfigurationDeactivatedEvent`, `V1BillingPortalConfigurationFeaturesChangedEvent`, `V1BillingPortalConfigurationReactivatedEvent` | Added | `BillingPortal.Configuration` |
| `V1CapabilityActiveEvent`, `V1CapabilityInactiveEvent`, `V1CapabilityRequirementsChangedEvent`, `V1CapabilityUnrequestedEvent` | Added | `Capability` |
| `V1ChargeBalanceTransactionCreatedEvent`, `V1ChargeDisputedEvent`, `V1ChargeFraudDetailsUpdatedEvent`, `V1ChargeReauthorizationFailedEvent`, `V1ChargeReauthorizationSucceededEvent` | Added | `Charge` |
| `V1ChargeDisputeAppealNeedsResponseEvent`, `V1ChargeDisputeAppealUnderReviewEvent`, `V1ChargeDisputeEnhancedEligibilityChangedEvent`, `V1ChargeDisputeEvidenceDueByChangedEvent`, `V1ChargeDisputeLostEvent`, `V1ChargeDisputeNeedsResponseEvent`, `V1ChargeDisputePreventedEvent`, `V1ChargeDisputeSmartDisputesAvailableEvent`, `V1ChargeDisputeSmartDisputesRequiresEvidenceEvent`, `V1ChargeDisputeSmartDisputesUnavailableEvent`, `V1ChargeDisputeUnderReviewEvent`, `V1ChargeDisputeWarningClosedEvent`, `V1ChargeDisputeWarningNeedsResponseEvent`, `V1ChargeDisputeWarningUnderReviewEvent`, `V1ChargeDisputeWonEvent` | Added | `Dispute` |
| `V1CheckoutSessionCreatedEvent` | Added | `Checkout.Session` |
| `V1CustomerAddressChangedEvent`, `V1CustomerDefaultSourceChangedEvent`, `V1CustomerDelinquentEvent`, `V1CustomerInvoiceSettingsChangedEvent`, `V1CustomerNoLongerDelinquentEvent`, `V1CustomerNoLongerTaxExemptEvent`, `V1CustomerTaxExemptEvent`, `V1CustomerTaxExemptReverseEvent` | Added | `Customer` |
| `V1CustomerSubscriptionTrialEndChangedEvent` | Added | `Subscription` |
| `V1CustomerTaxIdUnavailableEvent`, `V1CustomerTaxIdUnverifiedEvent`, `V1CustomerTaxIdVerifiedEvent` | Added | `TaxId` |
| `V1IssuingAuthorizationClosedEvent`, `V1IssuingAuthorizationExpiredEvent`, `V1IssuingAuthorizationReversedEvent` | Added | `Issuing.Authorization` |
| `V1IssuingCardActivatedEvent`, `V1IssuingCardCanceledEvent`, `V1IssuingCardCardDeliveredEvent`, `V1IssuingCardCardDeliveryFailedEvent`, `V1IssuingCardCardReturnedEvent`, `V1IssuingCardCardShippedEvent`, `V1IssuingCardDeactivatedEvent`, `V1IssuingCardOfflinePinActiveEvent`, `V1IssuingCardOfflinePinBlockedEvent`, `V1IssuingCardOfflinePinUpdatingEvent`, `V1IssuingCardOnlinePinActiveEvent`, `V1IssuingCardOnlinePinBlockedEvent`, `V1IssuingCardReplacedEvent` | Added | `Issuing.Card` |
| `V1IssuingCardholderActivatedEvent`, `V1IssuingCardholderBillingAddressChangedEvent`, `V1IssuingCardholderBlockedEvent`, `V1IssuingCardholderDeactivatedEvent`, `V1IssuingCardholderRequirementsChangedEvent`, `V1IssuingCardholderSpendingControlsChangedEvent` | Added | `Issuing.Cardholder` |
| `V1IssuingDisputeExpiredEvent`, `V1IssuingDisputeLostEvent`, `V1IssuingDisputeWonEvent` | Added | `Issuing.Dispute` |
| `V1IssuingPersonalizationDesignCreatedEvent` | Added | `Issuing.PersonalizationDesign` |
| `V1IssuingTokenActivatedEvent`, `V1IssuingTokenDeletedEvent`, `V1IssuingTokenMigratedEvent`, `V1IssuingTokenSuspendedEvent` | Added | `Issuing.Token` |
| `V1IssuingTransactionDisputeLinkedEvent` | Added | `Issuing.Transaction` |
| `V1MandateActiveEvent`, `V1MandateInactiveEvent`, `V1MandatePendingEvent` | Added | `Mandate` |
| `V1PaymentIntentRequiresCaptureEvent`, `V1PaymentIntentRequiresReauthorizationEvent` | Added | `PaymentIntent` |
| `V1PaymentLinkActivatedEvent`, `V1PaymentLinkDeactivatedEvent` | Added | `PaymentLink` |
| `V1PaymentMethodAllowRedisplayChangedEvent`, `V1PaymentMethodCreatedEvent` | Added | `PaymentMethod` |
| `V1PayoutInTransitEvent` | Added | `Payout` |
| `V1PersonAddressChangedEvent`, `V1PersonIdNumberChangedEvent`, `V1PersonRelationshipChangedEvent`, `V1PersonRequirementsChangedEvent` | Added | `Person` |
| `V1RadarEarlyFraudWarningActionableChangedEvent` | Added | `Radar.EarlyFraudWarning` |
| `V1RefundCanceledEvent`, `V1RefundPendingEvent`, `V1RefundRequiresActionEvent`, `V1RefundSucceededEvent` | Added | `Refund` |
| `V1ReportingReportTypeDataAvailableEvent` | Added | `Reporting.ReportType` |
| `V1ReviewApprovedEvent` | Added | `Review` |
| `V1SetupIntentProcessingEvent`, `V1SetupIntentRequiresConfirmationEvent`, `V1SetupIntentRequiresPaymentMethodEvent` | Added | `SetupIntent` |
| `V1SourceConsumedEvent`, `V1SourceMandateRevokedEvent`, `V1SourcePendingEvent` | Added | `Source` |
| `V1SubscriptionSchedulePhaseStartedEvent` | Added | `SubscriptionSchedule` |
| `V1TaxSettingsActiveEvent`, `V1TaxSettingsPendingEvent` | Added | `Tax.Settings` |
| `V1TaxRateActivatedEvent`, `V1TaxRateDeactivatedEvent` | Added | `TaxRate` |
| `V1TreasuryReceivedDebitFailedEvent`, `V1TreasuryReceivedDebitSucceededEvent` | Added | `Treasury.ReceivedDebit` |

#### Java

|  | Change | Event types |
| --- | --- | --- |
| `V1AccountBusinessTypeChangedEvent`, `V1AccountDetailsSubmittedEvent`, `V1AccountRequirementsChangedEvent`, `V1AccountTosAcceptanceChangedEvent` | Added | `Account` |
| `V1AccountExternalAccountDefaultForCurrencyChangedEvent`, `V1AccountExternalAccountErroredEvent`, `V1AccountExternalAccountPayoutMethodAddedEvent`, `V1AccountExternalAccountPayoutMethodRemovedEvent`, `V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent`, `V1AccountExternalAccountVerificationFailedEvent`, `V1CustomerSourceErroredEvent`, `V1CustomerSourceExpirationChangedEvent`, `V1CustomerSourceTokenizedAccountNumberDeactivatedEvent`, `V1CustomerSourceValidatedEvent`, `V1CustomerSourceVerificationFailedEvent`, `V1CustomerSourceVerifiedEvent`, `V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent`, `V1PaymentAttemptRecordEntryAuthenticatedEvent`, `V1PaymentAttemptRecordEntryAuthorizedEvent`, `V1PaymentAttemptRecordEntryCanceledEvent`, `V1PaymentAttemptRecordEntryCaptureInitiatedEvent`, `V1PaymentAttemptRecordEntryCaptureSettledEvent`, `V1PaymentAttemptRecordEntryFailedEvent`, `V1PaymentAttemptRecordEntryGuaranteedEvent`, `V1PaymentAttemptRecordEntryInitiatedEvent`, `V1PaymentAttemptRecordEntryRefundFailedEvent`, `V1PaymentAttemptRecordEntryRefundInitiatedEvent`, `V1PaymentAttemptRecordEntryRefundedEvent`, `V1ReserveHoldReleaseScheduleChangedEvent`, `V1ReservePlanPercentChangedEvent`, `V1SourceMandateNotificationPendingEvent`, `V1SourceMandateNotificationSubmittedEvent`, `V1SourceTransactionFailedEvent`, `V1SourceTransactionPendingEvent`, `V1SourceTransactionSucceededEvent` | Added | `` |
| `V1BillingCreditGrantExpiresAtChangedEvent`, `V1BillingCreditGrantVoidedEvent` | Added | `billing.CreditGrant` |
| `V1BillingPortalConfigurationDeactivatedEvent`, `V1BillingPortalConfigurationFeaturesChangedEvent`, `V1BillingPortalConfigurationReactivatedEvent` | Added | `billingportal.Configuration` |
| `V1CapabilityActiveEvent`, `V1CapabilityInactiveEvent`, `V1CapabilityRequirementsChangedEvent`, `V1CapabilityUnrequestedEvent` | Added | `Capability` |
| `V1ChargeBalanceTransactionCreatedEvent`, `V1ChargeDisputedEvent`, `V1ChargeFraudDetailsUpdatedEvent`, `V1ChargeReauthorizationFailedEvent`, `V1ChargeReauthorizationSucceededEvent` | Added | `Charge` |
| `V1ChargeDisputeAppealNeedsResponseEvent`, `V1ChargeDisputeAppealUnderReviewEvent`, `V1ChargeDisputeEnhancedEligibilityChangedEvent`, `V1ChargeDisputeEvidenceDueByChangedEvent`, `V1ChargeDisputeLostEvent`, `V1ChargeDisputeNeedsResponseEvent`, `V1ChargeDisputePreventedEvent`, `V1ChargeDisputeSmartDisputesAvailableEvent`, `V1ChargeDisputeSmartDisputesRequiresEvidenceEvent`, `V1ChargeDisputeSmartDisputesUnavailableEvent`, `V1ChargeDisputeUnderReviewEvent`, `V1ChargeDisputeWarningClosedEvent`, `V1ChargeDisputeWarningNeedsResponseEvent`, `V1ChargeDisputeWarningUnderReviewEvent`, `V1ChargeDisputeWonEvent` | Added | `Dispute` |
| `V1CheckoutSessionCreatedEvent` | Added | `checkout.Session` |
| `V1CustomerAddressChangedEvent`, `V1CustomerDefaultSourceChangedEvent`, `V1CustomerDelinquentEvent`, `V1CustomerInvoiceSettingsChangedEvent`, `V1CustomerNoLongerDelinquentEvent`, `V1CustomerNoLongerTaxExemptEvent`, `V1CustomerTaxExemptEvent`, `V1CustomerTaxExemptReverseEvent` | Added | `Customer` |
| `V1CustomerSubscriptionTrialEndChangedEvent` | Added | `Subscription` |
| `V1CustomerTaxIdUnavailableEvent`, `V1CustomerTaxIdUnverifiedEvent`, `V1CustomerTaxIdVerifiedEvent` | Added | `TaxId` |
| `V1IssuingAuthorizationClosedEvent`, `V1IssuingAuthorizationExpiredEvent`, `V1IssuingAuthorizationReversedEvent` | Added | `issuing.Authorization` |
| `V1IssuingCardActivatedEvent`, `V1IssuingCardCanceledEvent`, `V1IssuingCardCardDeliveredEvent`, `V1IssuingCardCardDeliveryFailedEvent`, `V1IssuingCardCardReturnedEvent`, `V1IssuingCardCardShippedEvent`, `V1IssuingCardDeactivatedEvent`, `V1IssuingCardOfflinePinActiveEvent`, `V1IssuingCardOfflinePinBlockedEvent`, `V1IssuingCardOfflinePinUpdatingEvent`, `V1IssuingCardOnlinePinActiveEvent`, `V1IssuingCardOnlinePinBlockedEvent`, `V1IssuingCardReplacedEvent` | Added | `issuing.Card` |
| `V1IssuingCardholderActivatedEvent`, `V1IssuingCardholderBillingAddressChangedEvent`, `V1IssuingCardholderBlockedEvent`, `V1IssuingCardholderDeactivatedEvent`, `V1IssuingCardholderRequirementsChangedEvent`, `V1IssuingCardholderSpendingControlsChangedEvent` | Added | `issuing.Cardholder` |
| `V1IssuingDisputeExpiredEvent`, `V1IssuingDisputeLostEvent`, `V1IssuingDisputeWonEvent` | Added | `issuing.Dispute` |
| `V1IssuingPersonalizationDesignCreatedEvent` | Added | `issuing.PersonalizationDesign` |
| `V1IssuingTokenActivatedEvent`, `V1IssuingTokenDeletedEvent`, `V1IssuingTokenMigratedEvent`, `V1IssuingTokenSuspendedEvent` | Added | `issuing.Token` |
| `V1IssuingTransactionDisputeLinkedEvent` | Added | `issuing.Transaction` |
| `V1MandateActiveEvent`, `V1MandateInactiveEvent`, `V1MandatePendingEvent` | Added | `Mandate` |
| `V1PaymentIntentRequiresCaptureEvent`, `V1PaymentIntentRequiresReauthorizationEvent` | Added | `PaymentIntent` |
| `V1PaymentLinkActivatedEvent`, `V1PaymentLinkDeactivatedEvent` | Added | `PaymentLink` |
| `V1PaymentMethodAllowRedisplayChangedEvent`, `V1PaymentMethodCreatedEvent` | Added | `PaymentMethod` |
| `V1PayoutInTransitEvent` | Added | `Payout` |
| `V1PersonAddressChangedEvent`, `V1PersonIdNumberChangedEvent`, `V1PersonRelationshipChangedEvent`, `V1PersonRequirementsChangedEvent` | Added | `Person` |
| `V1RadarEarlyFraudWarningActionableChangedEvent` | Added | `radar.EarlyFraudWarning` |
| `V1RefundCanceledEvent`, `V1RefundPendingEvent`, `V1RefundRequiresActionEvent`, `V1RefundSucceededEvent` | Added | `Refund` |
| `V1ReportingReportTypeDataAvailableEvent` | Added | `reporting.ReportType` |
| `V1ReviewApprovedEvent` | Added | `Review` |
| `V1SetupIntentProcessingEvent`, `V1SetupIntentRequiresConfirmationEvent`, `V1SetupIntentRequiresPaymentMethodEvent` | Added | `SetupIntent` |
| `V1SourceConsumedEvent`, `V1SourceMandateRevokedEvent`, `V1SourcePendingEvent` | Added | `Source` |
| `V1SubscriptionSchedulePhaseStartedEvent` | Added | `SubscriptionSchedule` |
| `V1TaxSettingsActiveEvent`, `V1TaxSettingsPendingEvent` | Added | `tax.Settings` |
| `V1TaxRateActivatedEvent`, `V1TaxRateDeactivatedEvent` | Added | `TaxRate` |
| `V1TreasuryReceivedDebitFailedEvent`, `V1TreasuryReceivedDebitSucceededEvent` | Added | `treasury.ReceivedDebit` |

#### Node.js

|  | Change | Event types |
| --- | --- | --- |
| `V1AccountBusinessTypeChangedEvent`, `V1AccountDetailsSubmittedEvent`, `V1AccountRequirementsChangedEvent`, `V1AccountTosAcceptanceChangedEvent` | Added | `Account` |
| `V1AccountExternalAccountDefaultForCurrencyChangedEvent`, `V1AccountExternalAccountErroredEvent`, `V1AccountExternalAccountPayoutMethodAddedEvent`, `V1AccountExternalAccountPayoutMethodRemovedEvent`, `V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent`, `V1AccountExternalAccountVerificationFailedEvent`, `V1CustomerSourceErroredEvent`, `V1CustomerSourceExpirationChangedEvent`, `V1CustomerSourceTokenizedAccountNumberDeactivatedEvent`, `V1CustomerSourceValidatedEvent`, `V1CustomerSourceVerificationFailedEvent`, `V1CustomerSourceVerifiedEvent`, `V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent`, `V1PaymentAttemptRecordEntryAuthenticatedEvent`, `V1PaymentAttemptRecordEntryAuthorizedEvent`, `V1PaymentAttemptRecordEntryCanceledEvent`, `V1PaymentAttemptRecordEntryCaptureInitiatedEvent`, `V1PaymentAttemptRecordEntryCaptureSettledEvent`, `V1PaymentAttemptRecordEntryFailedEvent`, `V1PaymentAttemptRecordEntryGuaranteedEvent`, `V1PaymentAttemptRecordEntryInitiatedEvent`, `V1PaymentAttemptRecordEntryRefundFailedEvent`, `V1PaymentAttemptRecordEntryRefundInitiatedEvent`, `V1PaymentAttemptRecordEntryRefundedEvent`, `V1ReserveHoldReleaseScheduleChangedEvent`, `V1ReservePlanPercentChangedEvent`, `V1SourceMandateNotificationPendingEvent`, `V1SourceMandateNotificationSubmittedEvent`, `V1SourceTransactionFailedEvent`, `V1SourceTransactionPendingEvent`, `V1SourceTransactionSucceededEvent` | Added | `` |
| `V1BillingCreditGrantExpiresAtChangedEvent`, `V1BillingCreditGrantVoidedEvent` | Added | `Billing.CreditGrant` |
| `V1BillingPortalConfigurationDeactivatedEvent`, `V1BillingPortalConfigurationFeaturesChangedEvent`, `V1BillingPortalConfigurationReactivatedEvent` | Added | `BillingPortal.Configuration` |
| `V1CapabilityActiveEvent`, `V1CapabilityInactiveEvent`, `V1CapabilityRequirementsChangedEvent`, `V1CapabilityUnrequestedEvent` | Added | `Capability` |
| `V1ChargeBalanceTransactionCreatedEvent`, `V1ChargeDisputedEvent`, `V1ChargeFraudDetailsUpdatedEvent`, `V1ChargeReauthorizationFailedEvent`, `V1ChargeReauthorizationSucceededEvent` | Added | `Charge` |
| `V1ChargeDisputeAppealNeedsResponseEvent`, `V1ChargeDisputeAppealUnderReviewEvent`, `V1ChargeDisputeEnhancedEligibilityChangedEvent`, `V1ChargeDisputeEvidenceDueByChangedEvent`, `V1ChargeDisputeLostEvent`, `V1ChargeDisputeNeedsResponseEvent`, `V1ChargeDisputePreventedEvent`, `V1ChargeDisputeSmartDisputesAvailableEvent`, `V1ChargeDisputeSmartDisputesRequiresEvidenceEvent`, `V1ChargeDisputeSmartDisputesUnavailableEvent`, `V1ChargeDisputeUnderReviewEvent`, `V1ChargeDisputeWarningClosedEvent`, `V1ChargeDisputeWarningNeedsResponseEvent`, `V1ChargeDisputeWarningUnderReviewEvent`, `V1ChargeDisputeWonEvent` | Added | `Dispute` |
| `V1CheckoutSessionCreatedEvent` | Added | `Checkout.Session` |
| `V1CustomerAddressChangedEvent`, `V1CustomerDefaultSourceChangedEvent`, `V1CustomerDelinquentEvent`, `V1CustomerInvoiceSettingsChangedEvent`, `V1CustomerNoLongerDelinquentEvent`, `V1CustomerNoLongerTaxExemptEvent`, `V1CustomerTaxExemptEvent`, `V1CustomerTaxExemptReverseEvent` | Added | `Customer` |
| `V1CustomerSubscriptionTrialEndChangedEvent` | Added | `Subscription` |
| `V1CustomerTaxIdUnavailableEvent`, `V1CustomerTaxIdUnverifiedEvent`, `V1CustomerTaxIdVerifiedEvent` | Added | `TaxId` |
| `V1IssuingAuthorizationClosedEvent`, `V1IssuingAuthorizationExpiredEvent`, `V1IssuingAuthorizationReversedEvent` | Added | `Issuing.Authorization` |
| `V1IssuingCardActivatedEvent`, `V1IssuingCardCanceledEvent`, `V1IssuingCardCardDeliveredEvent`, `V1IssuingCardCardDeliveryFailedEvent`, `V1IssuingCardCardReturnedEvent`, `V1IssuingCardCardShippedEvent`, `V1IssuingCardDeactivatedEvent`, `V1IssuingCardOfflinePinActiveEvent`, `V1IssuingCardOfflinePinBlockedEvent`, `V1IssuingCardOfflinePinUpdatingEvent`, `V1IssuingCardOnlinePinActiveEvent`, `V1IssuingCardOnlinePinBlockedEvent`, `V1IssuingCardReplacedEvent` | Added | `Issuing.Card` |
| `V1IssuingCardholderActivatedEvent`, `V1IssuingCardholderBillingAddressChangedEvent`, `V1IssuingCardholderBlockedEvent`, `V1IssuingCardholderDeactivatedEvent`, `V1IssuingCardholderRequirementsChangedEvent`, `V1IssuingCardholderSpendingControlsChangedEvent` | Added | `Issuing.Cardholder` |
| `V1IssuingDisputeExpiredEvent`, `V1IssuingDisputeLostEvent`, `V1IssuingDisputeWonEvent` | Added | `Issuing.Dispute` |
| `V1IssuingPersonalizationDesignCreatedEvent` | Added | `Issuing.PersonalizationDesign` |
| `V1IssuingTokenActivatedEvent`, `V1IssuingTokenDeletedEvent`, `V1IssuingTokenMigratedEvent`, `V1IssuingTokenSuspendedEvent` | Added | `Issuing.Token` |
| `V1IssuingTransactionDisputeLinkedEvent` | Added | `Issuing.Transaction` |
| `V1MandateActiveEvent`, `V1MandateInactiveEvent`, `V1MandatePendingEvent` | Added | `Mandate` |
| `V1PaymentIntentRequiresCaptureEvent`, `V1PaymentIntentRequiresReauthorizationEvent` | Added | `PaymentIntent` |
| `V1PaymentLinkActivatedEvent`, `V1PaymentLinkDeactivatedEvent` | Added | `PaymentLink` |
| `V1PaymentMethodAllowRedisplayChangedEvent`, `V1PaymentMethodCreatedEvent` | Added | `PaymentMethod` |
| `V1PayoutInTransitEvent` | Added | `Payout` |
| `V1PersonAddressChangedEvent`, `V1PersonIdNumberChangedEvent`, `V1PersonRelationshipChangedEvent`, `V1PersonRequirementsChangedEvent` | Added | `Person` |
| `V1RadarEarlyFraudWarningActionableChangedEvent` | Added | `Radar.EarlyFraudWarning` |
| `V1RefundCanceledEvent`, `V1RefundPendingEvent`, `V1RefundRequiresActionEvent`, `V1RefundSucceededEvent` | Added | `Refund` |
| `V1ReportingReportTypeDataAvailableEvent` | Added | `Reporting.ReportType` |
| `V1ReviewApprovedEvent` | Added | `Review` |
| `V1SetupIntentProcessingEvent`, `V1SetupIntentRequiresConfirmationEvent`, `V1SetupIntentRequiresPaymentMethodEvent` | Added | `SetupIntent` |
| `V1SourceConsumedEvent`, `V1SourceMandateRevokedEvent`, `V1SourcePendingEvent` | Added | `Source` |
| `V1SubscriptionSchedulePhaseStartedEvent` | Added | `SubscriptionSchedule` |
| `V1TaxSettingsActiveEvent`, `V1TaxSettingsPendingEvent` | Added | `Tax.Settings` |
| `V1TaxRateActivatedEvent`, `V1TaxRateDeactivatedEvent` | Added | `TaxRate` |
| `V1TreasuryReceivedDebitFailedEvent`, `V1TreasuryReceivedDebitSucceededEvent` | Added | `Treasury.ReceivedDebit` |

#### Go

|  | Change | Event types |
| --- | --- | --- |
| `V1AccountBusinessTypeChangedEvent`, `V1AccountDetailsSubmittedEvent`, `V1AccountRequirementsChangedEvent`, `V1AccountTosAcceptanceChangedEvent` | Added | `Account` |
| `V1AccountExternalAccountDefaultForCurrencyChangedEvent`, `V1AccountExternalAccountErroredEvent`, `V1AccountExternalAccountPayoutMethodAddedEvent`, `V1AccountExternalAccountPayoutMethodRemovedEvent`, `V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent`, `V1AccountExternalAccountVerificationFailedEvent`, `V1CustomerSourceErroredEvent`, `V1CustomerSourceExpirationChangedEvent`, `V1CustomerSourceTokenizedAccountNumberDeactivatedEvent`, `V1CustomerSourceValidatedEvent`, `V1CustomerSourceVerificationFailedEvent`, `V1CustomerSourceVerifiedEvent`, `V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent`, `V1PaymentAttemptRecordEntryAuthenticatedEvent`, `V1PaymentAttemptRecordEntryAuthorizedEvent`, `V1PaymentAttemptRecordEntryCanceledEvent`, `V1PaymentAttemptRecordEntryCaptureInitiatedEvent`, `V1PaymentAttemptRecordEntryCaptureSettledEvent`, `V1PaymentAttemptRecordEntryFailedEvent`, `V1PaymentAttemptRecordEntryGuaranteedEvent`, `V1PaymentAttemptRecordEntryInitiatedEvent`, `V1PaymentAttemptRecordEntryRefundFailedEvent`, `V1PaymentAttemptRecordEntryRefundInitiatedEvent`, `V1PaymentAttemptRecordEntryRefundedEvent`, `V1ReserveHoldReleaseScheduleChangedEvent`, `V1ReservePlanPercentChangedEvent`, `V1SourceMandateNotificationPendingEvent`, `V1SourceMandateNotificationSubmittedEvent`, `V1SourceTransactionFailedEvent`, `V1SourceTransactionPendingEvent`, `V1SourceTransactionSucceededEvent` | Added | `` |
| `V1BillingCreditGrantExpiresAtChangedEvent`, `V1BillingCreditGrantVoidedEvent` | Added | `BillingCreditGrant` |
| `V1BillingPortalConfigurationDeactivatedEvent`, `V1BillingPortalConfigurationFeaturesChangedEvent`, `V1BillingPortalConfigurationReactivatedEvent` | Added | `BillingPortalConfiguration` |
| `V1CapabilityActiveEvent`, `V1CapabilityInactiveEvent`, `V1CapabilityRequirementsChangedEvent`, `V1CapabilityUnrequestedEvent` | Added | `Capability` |
| `V1ChargeBalanceTransactionCreatedEvent`, `V1ChargeDisputedEvent`, `V1ChargeFraudDetailsUpdatedEvent`, `V1ChargeReauthorizationFailedEvent`, `V1ChargeReauthorizationSucceededEvent` | Added | `Charge` |
| `V1ChargeDisputeAppealNeedsResponseEvent`, `V1ChargeDisputeAppealUnderReviewEvent`, `V1ChargeDisputeEnhancedEligibilityChangedEvent`, `V1ChargeDisputeEvidenceDueByChangedEvent`, `V1ChargeDisputeLostEvent`, `V1ChargeDisputeNeedsResponseEvent`, `V1ChargeDisputePreventedEvent`, `V1ChargeDisputeSmartDisputesAvailableEvent`, `V1ChargeDisputeSmartDisputesRequiresEvidenceEvent`, `V1ChargeDisputeSmartDisputesUnavailableEvent`, `V1ChargeDisputeUnderReviewEvent`, `V1ChargeDisputeWarningClosedEvent`, `V1ChargeDisputeWarningNeedsResponseEvent`, `V1ChargeDisputeWarningUnderReviewEvent`, `V1ChargeDisputeWonEvent` | Added | `Dispute` |
| `V1CheckoutSessionCreatedEvent` | Added | `CheckoutSession` |
| `V1CustomerAddressChangedEvent`, `V1CustomerDefaultSourceChangedEvent`, `V1CustomerDelinquentEvent`, `V1CustomerInvoiceSettingsChangedEvent`, `V1CustomerNoLongerDelinquentEvent`, `V1CustomerNoLongerTaxExemptEvent`, `V1CustomerTaxExemptEvent`, `V1CustomerTaxExemptReverseEvent` | Added | `Customer` |
| `V1CustomerSubscriptionTrialEndChangedEvent` | Added | `Subscription` |
| `V1CustomerTaxIdUnavailableEvent`, `V1CustomerTaxIdUnverifiedEvent`, `V1CustomerTaxIdVerifiedEvent` | Added | `TaxID` |
| `V1IssuingAuthorizationClosedEvent`, `V1IssuingAuthorizationExpiredEvent`, `V1IssuingAuthorizationReversedEvent` | Added | `IssuingAuthorization` |
| `V1IssuingCardActivatedEvent`, `V1IssuingCardCanceledEvent`, `V1IssuingCardCardDeliveredEvent`, `V1IssuingCardCardDeliveryFailedEvent`, `V1IssuingCardCardReturnedEvent`, `V1IssuingCardCardShippedEvent`, `V1IssuingCardDeactivatedEvent`, `V1IssuingCardOfflinePinActiveEvent`, `V1IssuingCardOfflinePinBlockedEvent`, `V1IssuingCardOfflinePinUpdatingEvent`, `V1IssuingCardOnlinePinActiveEvent`, `V1IssuingCardOnlinePinBlockedEvent`, `V1IssuingCardReplacedEvent` | Added | `IssuingCard` |
| `V1IssuingCardholderActivatedEvent`, `V1IssuingCardholderBillingAddressChangedEvent`, `V1IssuingCardholderBlockedEvent`, `V1IssuingCardholderDeactivatedEvent`, `V1IssuingCardholderRequirementsChangedEvent`, `V1IssuingCardholderSpendingControlsChangedEvent` | Added | `IssuingCardholder` |
| `V1IssuingDisputeExpiredEvent`, `V1IssuingDisputeLostEvent`, `V1IssuingDisputeWonEvent` | Added | `IssuingDispute` |
| `V1IssuingPersonalizationDesignCreatedEvent` | Added | `IssuingPersonalizationDesign` |
| `V1IssuingTokenActivatedEvent`, `V1IssuingTokenDeletedEvent`, `V1IssuingTokenMigratedEvent`, `V1IssuingTokenSuspendedEvent` | Added | `IssuingToken` |
| `V1IssuingTransactionDisputeLinkedEvent` | Added | `IssuingTransaction` |
| `V1MandateActiveEvent`, `V1MandateInactiveEvent`, `V1MandatePendingEvent` | Added | `Mandate` |
| `V1PaymentIntentRequiresCaptureEvent`, `V1PaymentIntentRequiresReauthorizationEvent` | Added | `PaymentIntent` |
| `V1PaymentLinkActivatedEvent`, `V1PaymentLinkDeactivatedEvent` | Added | `PaymentLink` |
| `V1PaymentMethodAllowRedisplayChangedEvent`, `V1PaymentMethodCreatedEvent` | Added | `PaymentMethod` |
| `V1PayoutInTransitEvent` | Added | `Payout` |
| `V1PersonAddressChangedEvent`, `V1PersonIdNumberChangedEvent`, `V1PersonRelationshipChangedEvent`, `V1PersonRequirementsChangedEvent` | Added | `Person` |
| `V1RadarEarlyFraudWarningActionableChangedEvent` | Added | `RadarEarlyFraudWarning` |
| `V1RefundCanceledEvent`, `V1RefundPendingEvent`, `V1RefundRequiresActionEvent`, `V1RefundSucceededEvent` | Added | `Refund` |
| `V1ReportingReportTypeDataAvailableEvent` | Added | `ReportingReportType` |
| `V1ReviewApprovedEvent` | Added | `Review` |
| `V1SetupIntentProcessingEvent`, `V1SetupIntentRequiresConfirmationEvent`, `V1SetupIntentRequiresPaymentMethodEvent` | Added | `SetupIntent` |
| `V1SourceConsumedEvent`, `V1SourceMandateRevokedEvent`, `V1SourcePendingEvent` | Added | `Source` |
| `V1SubscriptionSchedulePhaseStartedEvent` | Added | `SubscriptionSchedule` |
| `V1TaxSettingsActiveEvent`, `V1TaxSettingsPendingEvent` | Added | `TaxSettings` |
| `V1TaxRateActivatedEvent`, `V1TaxRateDeactivatedEvent` | Added | `TaxRate` |
| `V1TreasuryReceivedDebitFailedEvent`, `V1TreasuryReceivedDebitSucceededEvent` | Added | `TreasuryReceivedDebit` |

#### .NET

|  | Change | Event types |
| --- | --- | --- |
| `V1AccountBusinessTypeChangedEvent`, `V1AccountDetailsSubmittedEvent`, `V1AccountRequirementsChangedEvent`, `V1AccountTosAcceptanceChangedEvent` | Added | `Account` |
| `V1AccountExternalAccountDefaultForCurrencyChangedEvent`, `V1AccountExternalAccountErroredEvent`, `V1AccountExternalAccountPayoutMethodAddedEvent`, `V1AccountExternalAccountPayoutMethodRemovedEvent`, `V1AccountExternalAccountTokenizedAccountNumberDeactivatedEvent`, `V1AccountExternalAccountVerificationFailedEvent`, `V1CustomerSourceErroredEvent`, `V1CustomerSourceExpirationChangedEvent`, `V1CustomerSourceTokenizedAccountNumberDeactivatedEvent`, `V1CustomerSourceValidatedEvent`, `V1CustomerSourceVerificationFailedEvent`, `V1CustomerSourceVerifiedEvent`, `V1PaymentAttemptRecordEntryAnomalousGuaranteedEvent`, `V1PaymentAttemptRecordEntryAuthenticatedEvent`, `V1PaymentAttemptRecordEntryAuthorizedEvent`, `V1PaymentAttemptRecordEntryCanceledEvent`, `V1PaymentAttemptRecordEntryCaptureInitiatedEvent`, `V1PaymentAttemptRecordEntryCaptureSettledEvent`, `V1PaymentAttemptRecordEntryFailedEvent`, `V1PaymentAttemptRecordEntryGuaranteedEvent`, `V1PaymentAttemptRecordEntryInitiatedEvent`, `V1PaymentAttemptRecordEntryRefundFailedEvent`, `V1PaymentAttemptRecordEntryRefundInitiatedEvent`, `V1PaymentAttemptRecordEntryRefundedEvent`, `V1ReserveHoldReleaseScheduleChangedEvent`, `V1ReservePlanPercentChangedEvent`, `V1SourceMandateNotificationPendingEvent`, `V1SourceMandateNotificationSubmittedEvent`, `V1SourceTransactionFailedEvent`, `V1SourceTransactionPendingEvent`, `V1SourceTransactionSucceededEvent` | Added | `` |
| `V1BillingCreditGrantExpiresAtChangedEvent`, `V1BillingCreditGrantVoidedEvent` | Added | `Billing.CreditGrant` |
| `V1BillingPortalConfigurationDeactivatedEvent`, `V1BillingPortalConfigurationFeaturesChangedEvent`, `V1BillingPortalConfigurationReactivatedEvent` | Added | `BillingPortal.Configuration` |
| `V1CapabilityActiveEvent`, `V1CapabilityInactiveEvent`, `V1CapabilityRequirementsChangedEvent`, `V1CapabilityUnrequestedEvent` | Added | `Capability` |
| `V1ChargeBalanceTransactionCreatedEvent`, `V1ChargeDisputedEvent`, `V1ChargeFraudDetailsUpdatedEvent`, `V1ChargeReauthorizationFailedEvent`, `V1ChargeReauthorizationSucceededEvent` | Added | `Charge` |
| `V1ChargeDisputeAppealNeedsResponseEvent`, `V1ChargeDisputeAppealUnderReviewEvent`, `V1ChargeDisputeEnhancedEligibilityChangedEvent`, `V1ChargeDisputeEvidenceDueByChangedEvent`, `V1ChargeDisputeLostEvent`, `V1ChargeDisputeNeedsResponseEvent`, `V1ChargeDisputePreventedEvent`, `V1ChargeDisputeSmartDisputesAvailableEvent`, `V1ChargeDisputeSmartDisputesRequiresEvidenceEvent`, `V1ChargeDisputeSmartDisputesUnavailableEvent`, `V1ChargeDisputeUnderReviewEvent`, `V1ChargeDisputeWarningClosedEvent`, `V1ChargeDisputeWarningNeedsResponseEvent`, `V1ChargeDisputeWarningUnderReviewEvent`, `V1ChargeDisputeWonEvent` | Added | `Dispute` |
| `V1CheckoutSessionCreatedEvent` | Added | `Checkout.Session` |
| `V1CustomerAddressChangedEvent`, `V1CustomerDefaultSourceChangedEvent`, `V1CustomerDelinquentEvent`, `V1CustomerInvoiceSettingsChangedEvent`, `V1CustomerNoLongerDelinquentEvent`, `V1CustomerNoLongerTaxExemptEvent`, `V1CustomerTaxExemptEvent`, `V1CustomerTaxExemptReverseEvent` | Added | `Customer` |
| `V1CustomerSubscriptionTrialEndChangedEvent` | Added | `Subscription` |
| `V1CustomerTaxIdUnavailableEvent`, `V1CustomerTaxIdUnverifiedEvent`, `V1CustomerTaxIdVerifiedEvent` | Added | `TaxId` |
| `V1IssuingAuthorizationClosedEvent`, `V1IssuingAuthorizationExpiredEvent`, `V1IssuingAuthorizationReversedEvent` | Added | `Issuing.Authorization` |
| `V1IssuingCardActivatedEvent`, `V1IssuingCardCanceledEvent`, `V1IssuingCardCardDeliveredEvent`, `V1IssuingCardCardDeliveryFailedEvent`, `V1IssuingCardCardReturnedEvent`, `V1IssuingCardCardShippedEvent`, `V1IssuingCardDeactivatedEvent`, `V1IssuingCardOfflinePinActiveEvent`, `V1IssuingCardOfflinePinBlockedEvent`, `V1IssuingCardOfflinePinUpdatingEvent`, `V1IssuingCardOnlinePinActiveEvent`, `V1IssuingCardOnlinePinBlockedEvent`, `V1IssuingCardReplacedEvent` | Added | `Issuing.Card` |
| `V1IssuingCardholderActivatedEvent`, `V1IssuingCardholderBillingAddressChangedEvent`, `V1IssuingCardholderBlockedEvent`, `V1IssuingCardholderDeactivatedEvent`, `V1IssuingCardholderRequirementsChangedEvent`, `V1IssuingCardholderSpendingControlsChangedEvent` | Added | `Issuing.Cardholder` |
| `V1IssuingDisputeExpiredEvent`, `V1IssuingDisputeLostEvent`, `V1IssuingDisputeWonEvent` | Added | `Issuing.Dispute` |
| `V1IssuingPersonalizationDesignCreatedEvent` | Added | `Issuing.PersonalizationDesign` |
| `V1IssuingTokenActivatedEvent`, `V1IssuingTokenDeletedEvent`, `V1IssuingTokenMigratedEvent`, `V1IssuingTokenSuspendedEvent` | Added | `Issuing.Token` |
| `V1IssuingTransactionDisputeLinkedEvent` | Added | `Issuing.Transaction` |
| `V1MandateActiveEvent`, `V1MandateInactiveEvent`, `V1MandatePendingEvent` | Added | `Mandate` |
| `V1PaymentIntentRequiresCaptureEvent`, `V1PaymentIntentRequiresReauthorizationEvent` | Added | `PaymentIntent` |
| `V1PaymentLinkActivatedEvent`, `V1PaymentLinkDeactivatedEvent` | Added | `PaymentLink` |
| `V1PaymentMethodAllowRedisplayChangedEvent`, `V1PaymentMethodCreatedEvent` | Added | `PaymentMethod` |
| `V1PayoutInTransitEvent` | Added | `Payout` |
| `V1PersonAddressChangedEvent`, `V1PersonIdNumberChangedEvent`, `V1PersonRelationshipChangedEvent`, `V1PersonRequirementsChangedEvent` | Added | `Person` |
| `V1RadarEarlyFraudWarningActionableChangedEvent` | Added | `Radar.EarlyFraudWarning` |
| `V1RefundCanceledEvent`, `V1RefundPendingEvent`, `V1RefundRequiresActionEvent`, `V1RefundSucceededEvent` | Added | `Refund` |
| `V1ReportingReportTypeDataAvailableEvent` | Added | `Reporting.ReportType` |
| `V1ReviewApprovedEvent` | Added | `Review` |
| `V1SetupIntentProcessingEvent`, `V1SetupIntentRequiresConfirmationEvent`, `V1SetupIntentRequiresPaymentMethodEvent` | Added | `SetupIntent` |
| `V1SourceConsumedEvent`, `V1SourceMandateRevokedEvent`, `V1SourcePendingEvent` | Added | `Source` |
| `V1SubscriptionSchedulePhaseStartedEvent` | Added | `SubscriptionSchedule` |
| `V1TaxSettingsActiveEvent`, `V1TaxSettingsPendingEvent` | Added | `Tax.Settings` |
| `V1TaxRateActivatedEvent`, `V1TaxRateDeactivatedEvent` | Added | `TaxRate` |
| `V1TreasuryReceivedDebitFailedEvent`, `V1TreasuryReceivedDebitSucceededEvent` | Added | `Treasury.ReceivedDebit` |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-12-16.endive`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v22.0.0](https://github.com/stripe/stripe-ruby/releases/tag/v22.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.2.0](https://github.com/stripe/stripe-python/releases/tag/v17.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v24.0.0](https://github.com/stripe/stripe-php/releases/tag/v24.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v35.0.0](https://github.com/stripe/stripe-java/releases/tag/v35.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.3.0](https://github.com/stripe/stripe-node/releases/tag/v23.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.3.0](https://github.com/stripe/stripe-go/releases/tag/v87.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.3.0](https://github.com/stripe/stripe-dotnet/releases/tag/v53.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
