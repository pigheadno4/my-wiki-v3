<!-- Source URL: https://docs.stripe.com/disputes/categories -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Dispute reason code categories

Provide evidence for network reason codes to support your dispute response.

Payment methods, such as cards, digital wallets, and buy now, pay later, use codes to identify specific dispute reasons. Because these reasons often overlap across payment networks, Stripe groups the codes into categories based on the type of claim and the evidence required to challenge it. You can manage disputes through the [Dashboard](https://docs.stripe.com/disputes/responding.md) or [API](https://docs.stripe.com/disputes/api.md).

## Reason code categories 

The following tables map each payment method’s dispute reason codes to Stripe categories. For card disputes, the network reason code is available on the [Dispute object](https://docs.stripe.com/api/disputes/object.md#dispute_object-payment_method_details-card-network_reason_code). For more information about Visa, Mastercard, and American Express, see [Dispute reason codes](https://docs.stripe.com/disputes/reason-codes-defense-requirements.md).

### Visa 

| Stripe category | Visa code |
| --- | --- |
| Credit not processed | - 13.6 Credit not processed - 13.7 Canceled merchandise or services |
| Duplicate | - 12.6.1 Duplicate processing - 12.6.2 Paid by other means |
| Fraudulent | - 33 Fraud analysis request - 10.1 EMV liability shift counterfeit fraud - 10.2 EMV liability shift non-counterfeit fraud - 10.3 Other fraud - card present environment - 10.4 Other fraud - card absent environment - 10.5 Visa Fraud Monitoring Program |
| General | - 28 Request for copy bearing signature - 30 Cardholder request due to dispute - 34 Legal process request - 11.1 Card recovery bulletin - 11.2 Declined authorization - 11.3 No authorization - 12.1 Late presentment - 12.2 Incorrect transaction code - 12.3 Incorrect currency - 12.4 Incorrect account number - 12.5 Incorrect amount - 12.7 Invalid data - 13.8 Original credit transaction not accepted |
| Product not received | - 13.1 Merchandise or services not received - 13.9 Non-receipt of cash or load transaction value |
| Product unacceptable | - 13.3 Not as described or defective merchandise or services - 13.4 Counterfeit merchandise - 13.5 Misrepresentation |
| Subscription canceled | - 13.2 Canceled recurring |
| Noncompliant | - C028 Refinancing of an existing debit - C030 Delayed or amended charges - C031 Sold paper - C034 Merchant processed credit without a previous debit - C035 Merchant must process a reversal if sale processed in error - C036 Electronic commerce transaction - C038 T&E advance deposit service - C045 Dispute reduction service returned - C048 Split transaction - C050 Other, see attached documentation - C071 Prohibitions - C081 Limits of fee collection - C0135	Improperly assessed surcharge |
| Unrecognized | None |

### Mastercard 

| Stripe category | Mastercard code |
| --- | --- |
| Credit not processed | - 4860 Credit not processed - 4860 Timeshares - 4860 Credit posted as a purchase |
| Duplicate | - 4834 Transaction amount differs - 4834 Cardholder debited more than once for the same goods or services - 4834 ATM disputes - 4834 Charges for loss, theft, or damages - 4834 Late presentment - 4834 POI currency conversion (Dynamic Currency Conversion) - 4834 Merchant credit correcting error resulting in cardholder currency exchange loss - 4834 Improper merchant surcharge (Intra-European and Inter-European transactions only) - 4834 Unreasonable amount (Intra-European Economic Area (EEA) transactions only) |
| Fraudulent | - 6341 Fraud investigation - 4837 No cardholder authorization - 4849 Questionable merchant activity - 4870 Chip liability shift - 4871 Chip liability shift — Lost/Stolen/Never Received Issue (NRI) Fraud |
| General | - 6305 Cardholder doesn’t agree with amount billed - 6322 Request transaction certificate for a chip transaction - 6323 Cardholder needs information for personal records - 6342 Potential chargeback or compliance documentation is required - 6343 IIAS audit (for healthcare transactions only) - 6390 Identifies a syntax error return - 4808 General chargeback and general arbitration chargeback - 4807 Deprecated - 4812 Account number not on file - 4859 Addendum, no-show, or ATM dispute - 4859 German domestic rule - card acceptor unwilling or unable to render services - 4859 Addendum dispute - 4859 No-show hotel charge - 4831 Transaction amount differs - 4831 Cardholder debited more than once for the same goods or services - 4831 Merchant credit correcting error resulting in cardholder currency exchange loss - 4842 DEPRECATED: Late presentment - 4846 DEPRECATED: POI currency conversion (Dynamic Currency Conversion) - 4901 Required documentation not received to support second presentment - 4902 Documentation received was illegible - 4903 Scanning error — unrelated documents or partial scan - 4905 Acquirer Reference Data (ARD) doesn’t match or is invalid - 4908 Invalid Acquirer Reference Data - documentation received - 4999 Domestic chargeback dispute (Europe region only) - 4968 bad code - needs investigation - 4840 bad code - needs investigation |
| Product not received | - 4855 Transaction didn’t complete |
| Product unacceptable | - 4853 General defective/not as described - 4853 Goods or services were either not as described or defective - 4853 Goods or services not provided - 4853 Failed travel merchant (Intra-EEA and domestic European transactions only) - 4853 Digital goods purchase of 25 USD or less - 4853 Credit not processed - 4853 Counterfeit goods - 4853 Cardholder dispute of a recurring transaction - 4853 Issuer dispute of a recurring transaction - 4853 Addendum dispute - 4853 No-show hotel charge - 4853 Transaction didn’t complete - 4853 Timeshares - 4853 Credit posted as a purchase |
| Subscription canceled | - 4841 Digital goods purchase of 25 USD or less - 4841 Canceled recurring or digital goods transactions - 4841 Cardholder dispute of a recurring transaction - 4841 Issuer dispute of a recurring transaction |
| Noncompliant | None |
| Unrecognized | - 6321 Cardholder doesn’t recognize transaction - 4863 Cardholder doesn’t recognize — potential fraud |

### American Express 

| Stripe category | American Express code |
| --- | --- |
| Credit not processed | - A01	Charge amount exceeds authorization amount - C02	Credit not processed - C04	Goods/services returned or refused - C05	Goods/services canceled - C18	“No show” or CARDeposit canceled - P03	Credit processed as charge - P05	Incorrect charge amount - 061	Credit processed as charge - 062	Charge processed as credit - 154	Goods/services canceled or refused - 158	Goods returned (request credit) - 170	Canceled lodging reservation/CARDeposit not received - 175	Credit not processed - 680	Incorrect charge amount |
| Duplicate | - C14	Paid by other means - P08	Duplicate charge - 173	Duplicate charge - 684	Paid by other means |
| Fraudulent | - F10	Missing imprint - F24	Multiple ROCs - F29	Card not present - F30	EMV liability shift - counterfeit - F31	EMV Liability Shift - Lost/Stolen/Non-Received - FR2	Fraud Full Recourse Program - FR4	Immediate Chargeback Program - FR5	Immediate Chargeback Program - FR6	Partial Immediate Chargeback Program - 177	Unauthorized charge - 193	Fraudulent charge |
| General | - A02	No valid authorization - A08	Authorization approval expired - M10	Vehicle rental - capital damages, theft, or loss of use - R03	Insufficient reply - R13	No reply - M01	Chargeback authorization - P01	Unassigned card number - P04	Charge processed as credit - P07	Late submission - P22	Non-matching card number - P23	Currency discrepancy - M04	Merchant accepted - M11	Reversal due to credit - M36	See notes - M38	Reversal - M39	Correct a previous transaction - M42	Reversal request too late - S01	Reversal request denied - S04	Reversal request under review, please wait - OP1	General - 147	Charge paid by insurance company - 169	Charge submitted in an invalid currency - 693	Questioning charge for damage/theft/loss - S02	Reviewed support; won’t be debiting account - S03	Support received |
| Product not received | - C08	Goods/services not received or only partially received - 004	Product not received - 155	Goods not received (request credit) |
| Product unacceptable | - C31	Goods/services not as described - C32	Goods/services damaged or defective - 024	Goods damaged/defective - 059	Goods damaged/defective (request repair) - 063	Product quality unacceptable |
| Subscription canceled | - C28	Canceled recurring billing - 021	Goods/services canceled/expired |
| Unrecognized | - 127	Unrecognized charge - 176	Unrecognized charge (card not present) - 691	Requesting support |

### Discover 

| Stripe category | Discover code |
| --- | --- |
| Credit not processed | - 8002	Credit not processed |
| Duplicate | - 4534	Duplicate processing - 4865	Paid by other means |
| Fraudulent | - 6041	Transaction documentation request for fraud analysis - 4866	Fraud chip card counterfeit transaction - 4867	Fraud chip card and PIN transaction - 7010	Fraud card present transaction - 7030	Fraud card not present transaction |
| General | - 6021	Transaction documentation request - 6005	Transaction documentation request due to cardholder dispute - 6040	Good faith investigation - 4542	Late presentation - 4550	Credit/debit posted incorrectly - 4553	Cardholder disputes quality of goods or services - 4586	Altered amount - 4752	Doesn’t recognize - 4753	Invalid cardholder number - 4757	Violation of operating regulations - 4762	Good faith investigation - 4863	Authorization non-compliance - 6050	Disputes compliance |
| Product not received | - 4755	Non-receipt of goods or services - 4864	Non-receipt of cash from ATM |
| Product unacceptable | None |
| Subscription canceled | - 4541	Recurring payment |
| Unrecognized | None |

### Klarna 

| Stripe category | Klarna code |
| --- | --- |
| Credit not processed | - Return |
| Duplicate | - Already paid |
| Fraudulent | - Unauthorized purchase |
| General | - Incorrect invoice - Pandemic impact - High risk order |
| Product not received | - Goods not received |
| Product unacceptable | - Faulty goods |

### PayPal 

| Stripe category | PayPal code |
| --- | --- |
| Credit not processed | - Credit not processed |
| Duplicate | - Duplicate transaction - Payment by other means |
| Fraudulent | - Unauthorized |
| General | - Other - Problem with remittance |
| Product not received | - Merchandise or service not received |
| Product unacceptable | - Merchandise or service not as described |
| Subscription canceled | - Canceled recurring billing |
| Unrecognized | - Incorrect amount |

### Cash App Pay 

| Stripe category | Cash App Pay code |
| --- | --- |
| Unrecognized | - FR10 Customer has no knowledge of the payment - FR11 Customer has no knowledge of the payment and liability has shifted to the business due to collusion, fraud monitoring program thresholds, or any other reason. |
| Duplicate | - PE10 Payment was processed twice - PE12 Customer paid by other means |
| General | - PE11 Payment amount differs from agreed amount |
| Credit Not Processed | - CD10 Canceled services - CD13 The purchase was canceled or returned, but the refund hasn’t been processed. |
| Product Unacceptable | - CD11 Goods or services differ from agreed payment |
| Product Not Received | - CD12 Goods or services weren’t received |

### Instant Bank Payments 

Instant Bank Payments disputes don’t use the same categories as other payment methods. All use the dispute reason `debit_not_authorized`, with the underlying ACH return code as the network reason code.

| Return code | Reason | Description |
| --- | --- | --- |
| R10 | Unauthorized | The customer claims they didn’t authorize the debit. |
| R07 | Authorization revoked | The customer revoked an authorization they previously granted. |
| R08 | Payment stopped | The customer instructed their bank to stop the specific debit. |
| R11 | Not per terms | The debit wasn’t in accordance with the terms of the authorization. |
| R29 | Corporate not authorized | A corporate customer advises the debit wasn’t authorized. |
| R05 | Unauthorized (corporate SEC code) | A consumer account was debited without authorization using a corporate Standard Entry Class (SEC) code. |
| R31 | Permissible return | The return entry is permitted for corporate accounts with CCD and CTX entries. |

For evidence to submit in response to each return code, see [Disputed Instant Bank Payments](https://docs.stripe.com/payments/link/instant-bank-payments/disputed-payments.md).

## Category defense guidelines 

Select the category that matches your dispute reason to see guidelines for responding.

#### Credit not processed

The customer claims they’re entitled to a full or partial refund that you haven’t provided. They might have returned the product, not fully used it, or canceled the transaction. The transaction might also have been only partially fulfilled.

### How to prevent it 

- Clearly disclose your return or cancellation policy before purchase.
- Promptly honor your written policies when a customer requests a refund they’re entitled to.

### How to overturn it 

Provide evidence of one or more of the following:

- You already issued the refund the customer is entitled to.
- The customer isn’t entitled to a refund.
- The customer [withdrew the dispute](https://docs.stripe.com/disputes/withdrawing.md).

Choose the product type of the disputed transaction to see relevant evidence suggestions.

- **Physical product**: Tangible goods purchased in a store or shipped to the recipient. Evidence often proves the customer has the item.
- **Digital product or service**: Virtual goods or services that don’t have trackable shipping data. Evidence often proves the customer used, downloaded, or logged into the product or service.
- **Offline service**: Advance purchases, such as event tickets and reservations, where evidence of a cancellation policy can be relevant.

#### evidence you can submit for - Physical product

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| Your refund policy as provided to the customer, such as: - Text copied from your policy page. - A screenshot of the policy on a receipt. - A PDF of the relevant section of your business’s terms and conditions. | `refund_policy` |
| An explanation of how and where you provided the applicable policy to the customer before purchase. | `refund_policy_disclosure` |
| An explanation of why the customer isn’t entitled to a refund or, if you already issued a partial refund, an additional refund. | `refund_refusal_explanation` |
| Whether the customer tried to resolve the issue with you before filing the dispute. If they didn’t contact you, state that clearly.  Include any communications before the dispute, along with later conversations that clarify the facts. For example:  - A screenshot of a text conversation. - A PDF of an email exchange. - A PDF of your written account of a phone conversation, including contact dates. | `customer_communication` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - Whether you already issued the refund the customer is entitled to. - Whether the customer returned all or part of the merchandise, and whether the disputed amount exceeds the value of any unused portion. - Whether the cardholder withdrew the dispute. | `uncategorized_text` `uncategorized_file` |

#### evidence you can submit for - Digital product or service

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| Your cancellation or refund policy as provided to the customer, such as: - Text copied from your policy page. - A screenshot of the policy on a receipt. - A PDF of the relevant section of your business’s terms and conditions. | `cancellation_policy` `refund_policy` |
| An explanation of how and where you provided the applicable policy to the customer before purchase. | `cancellation_policy_disclosure` `refund_policy_disclosure` |
| An explanation of why the customer isn’t entitled to a cancellation or refund. | `cancellation_rebuttal` `refund_refusal_explanation` |
| Whether the customer tried to resolve the issue with you before filing the dispute. If they didn’t contact you, state that clearly.  Include any communications before the dispute, along with later conversations that clarify the facts. For example:  - A screenshot of a text conversation. - A PDF of an email exchange. - A PDF of your written account of a phone conversation, including contact dates. | `customer_communication` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing: - Whether you already issued the refund the cardholder is entitled to. - Whether the customer used all or part of the digital product or service, and whether the disputed amount exceeds the value of the unused portion. - Whether the cardholder withdrew the dispute. | `uncategorized_text` `uncategorized_file` |

#### evidence you can submit for - Offline service

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| Your refund policy as provided to the customer, such as: - Text copied from your policy page. - A screenshot of the policy on a receipt. - A PDF of the relevant section of your business’s terms and conditions. | `cancellation_policy` `refund_policy` |
| An explanation of how and where you provided the applicable policy to the customer before purchase. | `cancellation_policy_disclosure` `refund_policy_disclosure` |
| An explanation of why the customer isn’t entitled to a refund. | `cancellation_rebuttal` `refund_refusal_explanation` |
| Whether the customer tried to resolve the issue with you before filing the dispute. If they didn’t contact you, state that clearly.  Include any communications before the dispute, along with later conversations that clarify the facts. For example:  - A screenshot of a text conversation. - A PDF of an email exchange. - A PDF of your written account of a phone conversation, including contact dates. | `customer_communication` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - Whether you already issued the refund the cardholder is entitled to. - Whether the customer partially used the service, and whether the disputed amount exceeds the value of the unused portion. - Whether the cardholder withdrew the dispute. | `uncategorized_text` `uncategorized_file` |

#### Duplicate

The customer claims they were charged multiple times for the same product or service.

### How to prevent it 

- If you accidentally charge a customer’s card more than once for the same payment, promptly refund the duplicate charges and notify the customer.
- Send detailed receipts that explain the reason for each payment.
- If you built your own Stripe integration, make sure it can [handle errors](https://docs.stripe.com/api/errors/handling.md) without charging the customer twice.
- Promptly honor your written policies when a customer requests a refund they’re entitled to for a duplicate payment.

### How to overturn it 

Provide evidence of one or more of the following:

- Each payment was for a separate product or service.
- You already refunded the customer.
- The customer [withdrew the dispute](https://docs.stripe.com/disputes/withdrawing.md).

Choose the product type of the disputed transaction to see relevant evidence suggestions.

- **Physical product**: Tangible goods purchased in a store or shipped to the recipient. Evidence often proves the customer has the item.
- **Digital product or service**: Virtual goods or services that don’t have trackable shipping data. Evidence often proves the customer used, downloaded, or logged into the product or service.
- **Offline service**: Advance purchases, such as event tickets and reservations, where evidence of a cancellation policy can be relevant.

#### evidence you can submit for - Physical product

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| The charge ID of the earlier payment that appears to be a duplicate of the disputed payment. If no duplicate charge exists, select **All Fields** from the gear menu in the Dashboard and provide other relevant evidence instead of a duplicate charge ID. | `duplicate_charge_id` |
| An explanation of how the disputed payment differs from the payment the customer believes it duplicates. | `duplicate_charge_explanation` |
| Documentation that uniquely identifies the earlier payment, such as a receipt. Include comparable documentation for the disputed payment to show that the two payments are separate. Also include a separate shipping label or receipt for the earlier payment. If you shipped multiple products together, provide a packing list that identifies each purchase. | `duplicate_charge_documentation` |
| A shipping label or receipt for the product associated with the disputed payment. | `shipping_documentation` |
| Whether the customer tried to resolve the issue with you before filing the dispute. If they didn’t contact you, state that clearly.  Include any communications before the dispute, along with later conversations that clarify the facts. For example:  - A screenshot of a text conversation. - A PDF of an email exchange. - A PDF of your written account of a phone conversation, including contact dates. | `customer_communication` |
| Evidence that counters the dispute reason, such as:  - Receipts or other documentation showing that each payment was for a separate purchase of products or services. If the receipts don’t list the items purchased, include an itemized list. - A PDF or screenshot showing that you already issued the refund the cardholder is entitled to. - A PDF or screenshot showing that the cardholder withdrew the dispute. | `uncategorized_text` `uncategorized_file` |

#### evidence you can submit for - Digital product or service

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| The charge ID of the earlier payment that appears to be a duplicate of the disputed payment. If no duplicate charge exists, select **All Fields** from the gear menu in the Dashboard and provide other relevant evidence instead of a duplicate charge ID. | `duplicate_charge_id` |
| An explanation of how the disputed payment differs from the payment the customer believes it duplicates. | `duplicate_charge_explanation` |
| Documentation that uniquely identifies the earlier payment, such as a receipt. Include comparable documentation for the disputed payment to show that the two payments are separate. | `duplicate_charge_documentation` |
| Whether the customer tried to resolve the issue with you before filing the dispute. If they didn’t contact you, state that clearly.  Include any communications before the dispute, along with later conversations that clarify the facts. For example:  - A screenshot of a text conversation. - A PDF of an email exchange. - A PDF of your written account of a phone conversation, including contact dates. | `customer_communication` |
| Evidence that counters the dispute reason, such as:  - Receipts or other documentation showing that each payment was for a separate purchase of products or services. If the receipts don’t list the items purchased, include an itemized list. If you contacted the customer, address their concerns in your evidence. - A PDF or screenshot showing that you already issued the refund the cardholder is entitled to. - A PDF or screenshot showing that the cardholder withdrew the dispute. | `uncategorized_text` `uncategorized_file` |

#### evidence you can submit for - Offline service

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| The charge ID of the earlier payment that appears to be a duplicate of the disputed payment. If no duplicate charge exists, select **All Fields** from the gear menu in the Dashboard and provide other relevant evidence instead of a duplicate charge ID. | `duplicate_charge_id` |
| An explanation of how the disputed payment differs from the payment the customer believes it duplicates. | `duplicate_charge_explanation` |
| Documentation that uniquely identifies the earlier payment, such as a receipt. Include comparable documentation for the disputed payment to show that the two payments are separate. | `duplicate_charge_documentation` |
| A copy of the service agreement or other documentation for the disputed payment. | `service_documentation` |
| Whether the customer tried to resolve the issue with you before filing the dispute. If they didn’t contact you, state that clearly.  Include any communications before the dispute, along with later conversations that clarify the facts. For example:  - A screenshot of a text conversation. - A PDF of an email exchange. - A PDF of your written account of a phone conversation, including contact dates. | `customer_communication` |
| Evidence that counters the dispute reason, such as:  - Receipts or other documentation showing that each payment was for a separate purchase of products or services. If the receipts don’t list the items purchased, include an itemized list. If you contacted the customer, address their concerns in your evidence. - A PDF or screenshot showing that you already issued the refund the cardholder is entitled to. - A PDF or screenshot showing that the cardholder withdrew the dispute. | `uncategorized_text` `uncategorized_file` |

#### Fraudulent

Fraud is the most common dispute reason. The cardholder claims they didn’t authorize the payment, either because they don’t recognize a legitimate charge or because someone used their card fraudulently. These disputes are difficult to win because the claim is often valid. If you believe the payment was fraudulent, [accept the dispute](https://docs.stripe.com/disputes/responding.md).

### How to prevent it 

Focus on prevention because fraud disputes are difficult to win:

- Use a [statement descriptor](https://docs.stripe.com/get-started/account/statement-descriptors.md) that customers recognize and associate with your business name or website.
- Send [receipts](https://docs.stripe.com/receipts.md) after payment to help customers recognize their purchases.
- Follow the [best practices for preventing fraud](https://docs.stripe.com/risk/fraud/best-practices.md).

### How to overturn it 

Provide evidence of one or more of the following:

- The legitimate cardholder or an authorized representative, such as an employee or family member, made the payment.
- The payment was successfully authenticated with *3D Secure* (3D Secure (3DS) provides an additional layer of authentication for credit card transactions that protects businesses from liability for fraudulent card payments) and should qualify for liability shift. Stripe automatically provides the *Electronic Commerce Indicator (ECI)* (An Electronic Commerce Indicator (ECI) is a code returned alongside a 3D Secure authentication result. It indicates the authentication method and result and may be used subsequently to, for example, determine eligibility for liability shift).
- You already refunded the cardholder.
- The customer [withdrew the dispute](https://docs.stripe.com/disputes/withdrawing.md) or acknowledged that they recognize the charge and filed the fraud dispute in error.

Also provide the evidence marked with the (Compelling Evidence) badge in the following table. If the dispute qualifies for Visa’s [Compelling Evidence 3.0 (CE 3.0)](https://docs.stripe.com/disputes/best-practices.md#visa-ce-30) program, provide the required evidence, marked with the (Required for CE 3.0) badge on the [dispute response form](https://docs.stripe.com/disputes/responding.md).

> #### Visa reason code 10.5
> 
> Visa disputes with reason code 10.5 are rare and can’t be challenged. Visa considers these transactions fraudulent and doesn’t accept evidence for them.

Choose the product type of the disputed transaction to see relevant evidence suggestions.

- **Physical product**: Tangible goods purchased in a store or shipped to the recipient. Evidence often proves the customer has the item.
- **Digital product or service**: Virtual goods or services that don’t have trackable shipping data. Evidence often proves the customer used, downloaded, or logged into the product or service.
- **Offline service**: Advance purchases, such as event tickets and reservations, where evidence of a cancellation policy can be relevant.

#### evidence you can submit for - Physical product

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| Evidence, such as photographs or emails, linking the person who received the products to the cardholder or showing that the cardholder disputing the payment has the products. (Compelling Evidence) | `customer_communication` `uncategorized_text` `uncategorized_file` |
| Evidence that the person who signed for the products was authorized to do so by the cardholder or is known to them. If the products were collected from a physical location, provide:  - The cardholder’s signature on the pickup form. - A copy of the identification the cardholder presented. - Details of that identification. (Compelling Evidence) | `customer_signature` `uncategorized_text` `uncategorized_file` |
| The address you shipped the physical product to. It must match a billing address verified through [AVS](https://docs.stripe.com/risk/fraud/verification.md#avs-check) or belong to a business associated with the legitimate cardholder. (Compelling Evidence) | `shipping_address` |
| Documentation showing that you shipped the product to the address the cardholder provided. Include a shipping receipt or label with the cardholder’s full shipping address, if available. (Compelling Evidence) | `shipping_documentation` |
| The date you shipped the physical product, in a clear, human-readable format. This date must be before the dispute date. (Compelling Evidence) | `shipping_date` |
| The carrier that shipped the physical product, such as FedEx, UPS, or USPS. If you used multiple carriers for the purchase, separate their names with commas. (Compelling Evidence) | `shipping_carrier` |
| The tracking number provided by the carrier for the physical product. If the purchase has multiple tracking numbers, separate them with commas. When Stripe compiles your evidence into a single document, it adds detailed delivery information from the carrier for these tracking numbers. (Compelling Evidence) | `shipping_tracking_number` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - A signed order form for products purchased by mail or phone. - Evidence that a member of the cardholder’s family or household made the payment. - One or more undisputed payments made with the same card. - Evidence that payments made with the same card were disputed as fraudulent before the issuer authorized this payment. - Evidence that the card’s CVC was provided at purchase, but the issuer authorized the payment despite a failed check (`cvc_check` set to `fail`) or didn’t verify it (`cvc_check` set to `unchecked`). - For recurring payments, a legally binding contract between your business and the cardholder, evidence that the cardholder is using the products, and any previous undisputed payments. - Evidence that you already issued the refund the cardholder is entitled to. - Evidence that the cardholder withdrew the dispute. (Compelling Evidence) | `uncategorized_file` `uncategorized_text` |

#### evidence you can submit for - Digital product or service

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| The customer’s IP address at the time of purchase. (Compelling Evidence) | `customer_purchase_ip` |
| The customer’s name. (Compelling Evidence) | `customer_name` |
| The customer’s email address. (Compelling Evidence) | `customer_email_address` |
| Server or activity logs showing that the customer accessed or downloaded the digital product after payment. Include IP addresses, corresponding timestamps, and detailed activity records, if available. (Compelling Evidence) | `access_activity_log` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - The device’s geographic location at the date and time of the payment. - The device ID, number, and name, if applicable. - Evidence that a member of the cardholder’s family or household made the payment. - One or more undisputed payments made with the same card. - Evidence that payments made with the same card were disputed as fraudulent before the issuer authorized this payment. - Evidence that the card’s CVC was provided at purchase, but the issuer authorized the payment despite a failed check (`cvc_check` set to `fail`) or didn’t verify it (`cvc_check` set to `unchecked`). - Evidence that you already issued the refund the cardholder is entitled to. - Evidence that the cardholder withdrew the dispute. (Compelling Evidence) | `uncategorized_file` `uncategorized_text` |

#### evidence you can submit for - Offline service

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| Evidence, such as photographs or emails, linking the person who received the service to the cardholder or showing that the cardholder disputing the payment has used or is still using the service. (Compelling Evidence) | `customer_communication` `uncategorized_text` `uncategorized_file` |
| Evidence that the person who signed for the service was authorized to do so by the cardholder or is known to them. Provide any of the following, if available:  - The cardholder’s signature on the pickup form. - A copy of the identification the cardholder presented. - Details of that identification. (Compelling Evidence) | `customer_signature` `uncategorized_text` `uncategorized_file` |
| Documentation showing that you provided the service to the cardholder, including the date they received or began receiving it in a clear, human-readable format. Examples include a signed contract, work order, or other written agreement.  For passenger transportation, related services, or travel and expense transactions, provide evidence that you provided the service, along with any of the following:  - Proof that the ticket was received at the cardholder’s billing address. - Evidence of related payments, such as seat upgrades, extra baggage, or onboard purchases. - Details of loyalty program rewards earned or redeemed, including an associated address and phone number, that link the rewards to the cardholder. - Evidence that other payments related to the original payment, such as upgrades, weren’t disputed. (Compelling Evidence) | `service_date` `service_documentation` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - A signed order form for products purchased by mail or phone. - Evidence that a member of the cardholder’s family or household made the payment. - One or more undisputed payments made with the same card. - Evidence that payments made with the same card were disputed as fraudulent before the issuer authorized this payment. - Evidence that the card’s CVC was provided at purchase, but the issuer authorized the payment despite a failed check (`cvc_check` set to `fail`) or didn’t verify it (`cvc_check` set to `unchecked`). - For recurring payments, a legally binding contract between your business and the cardholder, evidence that the cardholder is using the products, and records of previous undisputed payments. - Evidence that you already issued the refund the cardholder is entitled to. - Evidence that the cardholder withdrew the dispute. (Compelling Evidence) | `uncategorized_file` `uncategorized_text` |

#### General

This dispute is uncategorized. Contact the customer to find out why they disputed the payment. Uncategorized disputes are rare for card payments.

#### Product not received

The customer claims they didn’t receive the products or services they purchased.

### How to prevent it 

- Ship physical products promptly after payment.
- Provide accurate shipping and delivery estimates, and notify customers of unexpected delays.
- Save shipping labels. Consider requiring a signature on delivery for high-value products.
- Give customers a way to contact you about delivery issues. For example, send payment [receipts](https://docs.stripe.com/receipts.md) they can reply to.
- For digital products or services, keep access logs or other documentation that links usage to the customer.
- Promptly honor your written policies when a customer requests a full or partial refund for products or services they didn’t receive.

### How to overturn it 

Provide evidence of one or more of the following:

- The product was delivered or the expected delivery date hasn’t passed.
- You already refunded the cardholder.
- The customer [withdrew the dispute](https://docs.stripe.com/disputes/withdrawing.md).

Choose the product type of the disputed transaction to see relevant evidence suggestions.

- **Physical product**: Tangible goods purchased in a store or shipped to the recipient. Evidence often proves the customer has the item.
- **Digital product or service**: Virtual goods or services that don’t have trackable shipping data. Evidence often proves the customer used, downloaded, or logged into the product or service.
- **Offline service**: Advance purchases, such as event tickets and reservations, where evidence of a cancellation policy can be relevant.

#### evidence you can submit for - Physical product

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| Evidence showing that the cardholder disputing the payment has the products. | `uncategorized_text` `uncategorized_file` |
| Whether the customer tried to resolve the issue with you before filing the dispute. If they didn’t contact you, state that clearly.  Include any communications before the dispute, along with later conversations that clarify the facts. For example:  - A screenshot of a text conversation. - A PDF of an email exchange. - A PDF of your written account of a phone conversation, including contact dates. | `customer_communication` |
| Evidence that someone signed for the products at pickup or delivery. If the products were collected from a physical location, provide:  - The cardholder’s signature on the pickup form. - A copy of the identification the cardholder presented. - Details of that identification. | `customer_signature` `uncategorized_text` `uncategorized_file` |
| The address you shipped the physical product to. It must match a billing address verified through [AVS](https://docs.stripe.com/risk/fraud/verification.md#avs-check) or belong to a business associated with the cardholder. | `shipping_address` |
| Documentation showing that you shipped the product to the address the cardholder provided. Include a shipping receipt or label with the cardholder’s full shipping address, if available. | `shipping_documentation` |
| The date you shipped the physical product, in a clear, human-readable format. | `shipping_date` |
| The carrier that shipped the physical product, such as FedEx, UPS, or USPS. If you used multiple carriers for the purchase, separate their names with commas. | `shipping_carrier` |
| The tracking number provided by the carrier for the physical product. If the purchase has multiple tracking numbers, separate them with commas. When Stripe compiles your evidence into a single document, it adds detailed delivery information from the carrier for these tracking numbers. | `shipping_tracking_number` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - The agreed-upon delivery date hasn’t passed. - For purchases split into multiple shipments, some shipments were delivered and the disputed amount exceeds the value of the undelivered shipments. - Customs is holding the shipment in the cardholder’s country. - You already issued the refund the cardholder is entitled to. - The cardholder withdrew the dispute. | `uncategorized_file` `uncategorized_text` |

#### evidence you can submit for - Digital product or service

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| The customer’s IP address at the time of purchase. | `customer_purchase_ip` |
| The customer’s name. | `customer_name` |
| The customer’s email address. | `customer_email_address` |
| Server or activity logs showing that the customer accessed or downloaded the digital product after payment. Include IP addresses, corresponding timestamps, and detailed activity records, if available. | `access_activity_log` |
| Whether the customer tried to resolve the issue with you before filing the dispute. If they didn’t contact you, state that clearly.  Include any communications before the dispute, along with later conversations that clarify the facts. For example:  - A screenshot of a text conversation. - A PDF of an email exchange. - A PDF of your written account of a phone conversation, including contact dates. | `customer_communication` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - The device’s geographic location at the date and time of the payment. - The device ID, number, and name, if applicable. - The agreed-upon delivery date hasn’t passed. - For purchases split into multiple electronic deliveries, some items were delivered and the disputed amount exceeds the value of the undelivered items. - You already issued the refund the cardholder is entitled to. - The cardholder withdrew the dispute. | `uncategorized_file` `uncategorized_text` |

#### evidence you can submit for - Offline service

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| Evidence showing that the cardholder disputing the payment received the service. | `uncategorized_text` `uncategorized_file` |
| Whether the customer tried to resolve the issue with you before filing the dispute. If they didn’t contact you, state that clearly.  Include any communications before the dispute, along with later conversations that clarify the facts. For example:  - A screenshot of a text conversation. - A PDF of an email exchange. - A PDF of your written account of a phone conversation, including contact dates. | `customer_communication` |
| Evidence that someone signed for the service. Provide the following, if available:  - The cardholder’s signature. - A copy of the identification the cardholder presented. - Details of that identification. | `customer_signature` `uncategorized_text` `uncategorized_file` |
| Documentation showing that you provided the service to the cardholder, including the date they received or began receiving it in a clear, human-readable format. Examples include a signed contract, work order, or other written agreement. | `service_date` `service_documentation` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - The agreed-upon service date hasn’t passed. - For purchases that included multiple services, the customer received some services and the disputed amount exceeds the value of those they didn’t receive. - Customs is holding the delivery in the cardholder’s country. - You already issued the refund the cardholder is entitled to. - The cardholder withdrew the dispute. | `uncategorized_file` `uncategorized_text` |

#### Product unacceptable

The customer received the product but claims it was damaged, defective, or inaccurately described before purchase.

### How to prevent it 

- Make sure product and service descriptions in advertisements, online listings, receipts, and phone order scripts are accurate, complete, and not misleading.
- Resolve the issue directly instead of referring the customer to the manufacturer. As the seller, you’re responsible for the product or service and must remain the customer’s point of contact.

### How to overturn it 

Provide evidence of one or more of the following:

- You accurately described the product or service before purchase.
- The product wasn’t damaged or defective.
- You already refunded the customer.
- The customer [withdrew the dispute](https://docs.stripe.com/disputes/withdrawing.md).

Choose the product type of the disputed transaction to see relevant evidence suggestions.

- **Physical product**: Tangible goods purchased in a store or shipped to the recipient. Evidence often proves the customer has the item.
- **Digital product or service**: Virtual goods or services that don’t have trackable shipping data. Evidence often proves the customer used, downloaded, or logged into the product or service.
- **Offline service**: Advance purchases, such as event tickets and reservations, where evidence of a cancellation policy can be relevant.

#### evidence you can submit for - Physical product

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| A description or images showing how you presented the product to the customer before purchase. | `product_description` `uncategorized_file` |
| Whether the customer tried to resolve the issue with you before filing the dispute. If they didn’t contact you, state that clearly.  Include any communications before the dispute, along with later conversations that clarify the facts. For example:  - A screenshot of a text conversation. - A PDF of an email exchange. - A PDF of your written account of a phone conversation, including contact dates. | `customer_communication` |
| Your refund policy and an explanation of how you disclosed it to the customer before purchase. Examples include:  - Text copied from your policy page. - A screenshot of the policy on a receipt. - A PDF of the relevant section of your business’s terms and conditions.  The issuer might consider this evidence depending on the card network and circumstances, so it’s generally worth including. | `refund_policy` `refund_policy_disclosure` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - Whether the customer returned the product. - If the product was partially used or consumed, whether the disputed amount exceeds the value of the unused portion. - Whether you already issued the refund the cardholder is entitled to. - Whether you already provided a replacement product. - Whether the cardholder withdrew the dispute. | `uncategorized_file` `uncategorized_text` |

#### evidence you can submit for - Digital product or service

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| A description or images showing how you presented the digital product or service to the customer before purchase. | `product_description` `uncategorized_file` |
| Whether the customer tried to resolve the issue with you before filing the dispute. If they didn’t contact you, state that clearly.  Include any communications before the dispute, along with later conversations that clarify the facts. For example:  - A screenshot of a text conversation. - A PDF of an email exchange. - A PDF of your written account of a phone conversation, including contact dates. | `customer_communication` |
| Server or activity logs showing that the cardholder accessed or downloaded the digital product. Include IP addresses, corresponding timestamps, and detailed activity records. | `access_activity_log` |
| Your refund policy and an explanation of how you disclosed it to the customer before purchase. Examples include:  - Text copied from your policy page. - A screenshot of the policy on a receipt. - A PDF of the relevant section of your business’s terms and conditions.  The issuer might consider this evidence depending on the card network and circumstances, so it’s generally worth including. | `refund_policy` `refund_policy_disclosure` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - If the product was partially used or consumed, whether the disputed amount exceeds the value of the unused portion. - Whether you already issued the refund the cardholder is entitled to. - Whether you already provided a replacement service. - Whether the cardholder withdrew the dispute. | `uncategorized_file` `uncategorized_text` |

#### evidence you can submit for - Offline service

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| A description or images showing how you presented the service to the customer before purchase. | `product_description` `uncategorized_file` |
| Whether the customer tried to resolve the issue with you before filing the dispute. If they didn’t contact you, state that clearly.  Include any communications before the dispute, along with later conversations that clarify the facts. For example:  - A screenshot of a text conversation. - A PDF of an email exchange. - A PDF of your written account of a phone conversation, including contact dates. | `customer_communication` |
| Your refund policy and an explanation of how you disclosed it to the customer before purchase. Examples include:  - Text copied from your policy page. - A screenshot of the policy on a receipt. - A PDF of the relevant section of your business’s terms and conditions.  The issuer might consider this evidence depending on the card network and circumstances, so it’s generally worth including. | `refund_policy` `refund_policy_disclosure` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - If the service was partially used, whether the disputed amount exceeds the value of the unused portion. - Whether you already issued the refund the cardholder is entitled to. - Whether you already provided a replacement service. - Whether the cardholder withdrew the dispute. | `uncategorized_file` `uncategorized_text` |

#### Subscription canceled

The customer claims you continued charging them after they canceled a subscription.

### How to prevent it 

- Promptly cancel subscriptions when customers request it and send them confirmation. If you use [Stripe Billing](https://docs.stripe.com/billing.md), also cancel the subscription in Stripe.
- Clearly state on your signup page that customers are agreeing to recurring payments and whether you’ll notify them before each payment.
- Clearly communicate your cancellation procedures and policies.

### How to overturn it 

Provide evidence of one or more of the following:

- The subscription was still active, and the customer knew about but didn’t follow your cancellation procedure.
- You already refunded the customer.
- The customer [withdrew the dispute](https://docs.stripe.com/disputes/withdrawing.md).

Choose the product type of the disputed transaction to see relevant evidence suggestions.

- **Physical product**: Tangible goods purchased in a store or shipped to the recipient. Evidence often proves the customer has the item.
- **Digital product or service**: Virtual goods or services that don’t have trackable shipping data. Evidence often proves the customer used, downloaded, or logged into the product or service.
- **Offline service**: Advance purchases, such as event tickets and reservations, where evidence of a cancellation policy can be relevant.

#### evidence you can submit for - Physical product

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| Your subscription cancellation policy as provided to the customer. | `cancellation_policy` |
| An explanation of how and where you provided the cancellation policy to the customer before purchase. | `cancellation_policy_disclosure` |
| An explanation of why the subscription wasn’t canceled or, if it was, why the payment is still valid. | `cancellation_rebuttal` |
| A notification you sent about the subscription’s renewal or continuation, or the customer’s acknowledgment that they continued using the product or service after the date they claim to have canceled, if available. | `customer_communication` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - The customer used the product before being billed for it as part of a recurring billing cycle. - If the product was partially used, whether the disputed amount exceeds the value of the unused portion. - The customer is mistaken about the cancellation date, for example, because the cancellation was scheduled for a future date. - The payment was an [installment payment](https://docs.stripe.com/payments/buy-now-pay-later.md). Some networks allow this dispute reason only for recurring transactions, not installments of a single payment. - You already issued the refund the cardholder is entitled to. - You already provided a replacement product. - The cardholder withdrew the dispute. | `uncategorized_file` `uncategorized_text` |

#### evidence you can submit for - Digital product or service

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| Your subscription cancellation policy as provided to the customer. | `cancellation_policy` |
| An explanation of how and where you provided the cancellation policy to the customer before purchase. | `cancellation_policy_disclosure` |
| An explanation of why the subscription wasn’t canceled or, if it was, why the disputed payment is still valid. | `cancellation_rebuttal` |
| A notification you sent about the subscription’s renewal or continuation, or the customer’s acknowledgment that they continued using the product or service after the date they claim to have canceled, if available. | `customer_communication` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - The controls customers can use to manage automated spending, monitor usage, and prevent unintended automated charges. - The customer used the digital product or service before being billed for it as part of a recurring billing cycle. - If the product was partially used, whether the disputed amount exceeds the value of the unused portion. - The customer is mistaken about the cancellation date, for example, because the cancellation was scheduled for a future date. - The payment was an [installment payment](https://docs.stripe.com/payments/buy-now-pay-later.md). Some networks allow this dispute reason only for recurring transactions, not installments of a single payment. - You already issued the refund the cardholder is entitled to. - You already provided a replacement product or service. - The cardholder withdrew the dispute. | `uncategorized_file` `uncategorized_text` |

#### evidence you can submit for - Offline service

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| Your subscription cancellation policy as provided to the customer. | `cancellation_policy` |
| An explanation of how and where you provided the cancellation policy to the customer before purchase. | `cancellation_policy_disclosure` |
| An explanation of why the subscription wasn’t canceled or, if it was, why the disputed payment is still valid. | `cancellation_rebuttal` |
| The date the cardholder received or began receiving the purchased service, in a clear, human-readable format. | `service_date` |
| Documentation showing that you provided the service to the cardholder, such as a signed contract, work order, or other written agreement. | `service_documentation` |
| A notification you sent about the subscription’s renewal or continuation, or the customer’s acknowledgment that they continued using the product or service after the date they claim to have canceled, if available. | `customer_communication` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - The customer used the service before being billed for it as part of a recurring billing cycle. - If the service was partially used, whether the disputed amount exceeds the value of the unused portion. - The customer is mistaken about the cancellation date, for example, because the cancellation was scheduled for a future date. - You already issued the refund the cardholder is entitled to. - You already provided a replacement service. - The cardholder withdrew the dispute. | `uncategorized_file` `uncategorized_text` |

#### Unrecognized

The customer doesn’t recognize the payment on their card statement. Treat this dispute the same way as a fraudulent dispute.

### How to prevent it 

- Use a [statement descriptor](https://docs.stripe.com/get-started/account/statement-descriptors.md) that customers recognize and associate with your business name or website.
- Send [receipts](https://docs.stripe.com/receipts.md) after payment to help customers recognize their purchases.

### How to overturn it 

Provide evidence of one or more of the following:

- The legitimate cardholder or an authorized representative, such as an employee or family member, made the payment.
- You already refunded the cardholder.
- The customer [withdrew the dispute](https://docs.stripe.com/disputes/withdrawing.md) or acknowledged that they recognize the charge and filed the dispute in error.

Choose the product type of the disputed transaction to see relevant evidence suggestions.

- **Physical product**: Tangible goods purchased in a store or shipped to the recipient. Evidence often proves the customer has the item.
- **Digital product or service**: Virtual goods or services that don’t have trackable shipping data. Evidence often proves the customer used, downloaded, or logged into the product or service.
- **Offline service**: Advance purchases, such as event tickets and reservations, where evidence of a cancellation policy can be relevant.

#### evidence you can submit for - Physical product

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| Evidence, such as photographs or emails, linking the person who received the products to the cardholder or showing that the cardholder disputing the payment has the products. | `customer_communication` `uncategorized_text` `uncategorized_file` |
| Evidence that the person who signed for the products was authorized to do so by the cardholder or is known to them. If the products were collected from a physical location, provide:  - The cardholder’s signature on the pickup form. - A copy of the identification the cardholder presented. - Details of that identification. | `customer_signature` `uncategorized_text` `uncategorized_file` |
| The address you shipped the physical product to. It must match a billing address verified through [AVS](https://docs.stripe.com/risk/fraud/verification.md#avs-check) or belong to a business associated with the legitimate cardholder. | `shipping_address` |
| Documentation showing that you shipped the product to the address the cardholder provided. Include a shipping receipt or label with the cardholder’s full shipping address, if available. | `shipping_documentation` |
| The date you shipped the physical product, in a clear, human-readable format. This date must be before the dispute date. | `shipping_date` |
| The carrier that shipped the physical product, such as FedEx, UPS, or USPS. If you used multiple carriers for the purchase, separate their names with commas. | `shipping_carrier` |
| The tracking number provided by the carrier for the physical product. If the purchase has multiple tracking numbers, separate them with commas. When Stripe compiles your evidence into a single document, it adds detailed delivery information from the carrier for these tracking numbers. | `shipping_tracking_number` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - A signed order form for products purchased by mail or phone. - Evidence that a member of the cardholder’s family or household made the payment. - One or more undisputed payments made with the same card. - Evidence that payments made with the same card were disputed as fraudulent before the issuer authorized this payment. - Evidence that the card’s CVC was provided at purchase, but the issuer authorized the payment despite a failed check (`cvc_check` set to `fail`) or didn’t verify it (`cvc_check` set to `unchecked`). - For recurring payments, a legally binding contract between your business and the cardholder, evidence that the cardholder is using the products, and records of previous undisputed payments. - Evidence that you already issued the refund the cardholder is entitled to. - Evidence that the cardholder withdrew the dispute. | `uncategorized_file` `uncategorized_text` |

#### evidence you can submit for - Digital product or service

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| The customer’s IP address at the time of purchase. | `customer_purchase_ip` |
| The customer’s name. | `customer_name` |
| The customer’s email address. | `customer_email_address` |
| Server or activity logs showing that the customer accessed or downloaded the digital product after payment. Include IP addresses, corresponding timestamps, and detailed activity records, if available. | `access_activity_log` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - The device’s geographic location at the date and time of the payment. - The device ID, number, and name, if applicable. - Evidence that a member of the cardholder’s family or household made the payment. - One or more undisputed payments made with the same card. - Evidence that payments made with the same card were disputed as fraudulent before the issuer authorized this payment. - Evidence that the card’s CVC was provided at purchase, but the issuer authorized the payment despite a failed check (`cvc_check` set to `fail`) or didn’t verify it (`cvc_check` set to `unchecked`). - Evidence that you already issued the refund the cardholder is entitled to. - Evidence that the cardholder withdrew the dispute. | `uncategorized_file` `uncategorized_text` |

#### evidence you can submit for - Offline service

| Recommended evidence | Dashboard label or API parameter |
| --- | --- |
| Evidence, such as photographs or emails, linking the person who received the service to the cardholder or showing that the cardholder disputing the payment has used or is still using the service. | `customer_communication` `uncategorized_text` `uncategorized_file` |
| Evidence that the person who signed for the service was authorized to do so by the cardholder or is known to them. Provide any of the following, if available:  - The cardholder’s signature on the pickup form. - A copy of the identification the cardholder presented. - Details of that identification. | `customer_signature` `uncategorized_text` `uncategorized_file` |
| Documentation showing that you provided the service to the cardholder, including the date they received or began receiving it in a clear, human-readable format. Examples include a signed contract, work order, or other written agreement.  For passenger transportation, related services, or travel and expense transactions, provide evidence that you delivered the service, along with any of the following:  - Proof that the ticket was received at the cardholder’s billing address. - Evidence of related payments, such as seat upgrades, extra baggage, or onboard purchases. - Details of loyalty program rewards earned or redeemed, including an associated address and phone number, that link the rewards to the cardholder. - Evidence that other payments related to the original payment, such as upgrades, weren’t disputed. | `service_date` `service_documentation` |
| Evidence that counters the dispute reason, such as a PDF or screenshot showing:  - A signed order form for products purchased by mail or phone. - Evidence that a member of the cardholder’s family or household made the payment. - One or more undisputed payments made with the same card. - Evidence that payments made with the same card were disputed as fraudulent before the issuer authorized this payment. - Evidence that the card’s CVC was provided at purchase, but the issuer authorized the payment despite a failed check (`cvc_check` set to `fail`) or didn’t verify it (`cvc_check` set to `unchecked`). - For recurring payments, a legally binding contract between your business and the cardholder, evidence that the cardholder is using the products, and records of previous undisputed payments. - Evidence that you already issued the refund the cardholder is entitled to. - Evidence that the cardholder withdrew the dispute. | `uncategorized_file` `uncategorized_text` |

#### Noncompliant

You can receive a Visa compliance dispute when the card issuer believes a transaction violates Visa’s network rules. If the parties can’t resolve the dispute, Visa resolves it for a fee.

If you contest a Visa compliance dispute, Stripe charges a network fee in addition to the applicable [dispute fees](https://stripe.com/pricing). Stripe refunds the network fee if you win. Learn how to [respond to Visa compliance disputes using the API](https://docs.stripe.com/disputes/api/visa-compliance.md).

> #### Visa pre-compliance disputes
> 
> Visa refers to compliance cases filed by issuers as pre-compliance disputes. For more information, see the [Visa rules](https://usa.visa.com/content/dam/VCOM/download/about-visa/visa-rules-public.pdf).

## See also

- [Understand fraud](https://docs.stripe.com/risk/fraud.md)
- [Respond to disputes](https://docs.stripe.com/disputes/responding.md)
- [Dispute reason codes](https://docs.stripe.com/disputes/reason-codes-defense-requirements.md)
- [Dispute withdrawals](https://docs.stripe.com/disputes/withdrawing.md)
