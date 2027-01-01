<!-- Source URL: https://docs.stripe.com/payments/sepa-debit -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# SEPA Direct Debit payments

Learn about Single Euro Payments Area (SEPA) Direct Debit, a common payment method in the European Union.

The [Single Euro Payments Area (SEPA)](https://en.wikipedia.org/wiki/Single_Euro_Payments_Area) is a European Union initiative that simplifies EUR-denominated bank debits within and across participating countries. Stripe supports the [SEPA Direct Debit Core scheme](https://www.europeanpaymentscouncil.eu/what-we-do/epc-payment-schemes/sepa-direct-debit/sepa-direct-debit-core-rulebook-and-implementation) for business and personal bank accounts. Stripe doesn’t support the SEPA Direct Debit B2B scheme.

To debit a bank account, collect the customer’s name and IBAN. For IBANs outside the European Economic Area (EEA), also collect the customer’s billing address, including `city`, `postal_code`, `line1`, and `country`. The customer must accept a mandate that authorizes the debit.
Payment method family: Bank debits
Single-use or reusable: Reusable
Payment method activation: Approval required
Payment confirmation timing: At least 6 business days after submission
Settlement timing: Standard payout schedule
Pricing: https://stripe.com/en-us/pricing/local-payment-methods#sepa-direct-debit
## Eligibility and availability 

### Account eligibility
Business location: AT, AU, BE, BG, CA, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GI, GR, HK, HR, HU, IE, IT, JP, LI, LT, LU, LV, MT, MX, NL, NO, NZ, PL, PT, RO, SE, SG, SI, SK, US
Business model: ✓ B2B, ✓ B2C
Business category: View list of prohibited and restricted business categories
Stripe’s [Prohibited and restricted businesses](https://stripe.com/restricted-businesses) list applies to SEPA Direct Debit, which also has additional restrictions. [View prohibited and restricted business categories](https://docs.stripe.com/payments/sepa-debit.md#prohibited-and-restricted-business-categories).

Your account might be reviewed after activation to confirm eligibility. While SEPA Direct Debit doesn’t enforce any additional website requirements, make sure that you provide a website that meets the [Stripe account activation requirements](https://support.stripe.com/questions/business-website-for-account-activation-faq). If Stripe restricts your SEPA Direct Debit capability, [contact Stripe support](https://support.stripe.com/) to appeal the decision.

### Verification requirements 

To use SEPA Direct Debit, you must complete additional [identity verification](https://support.stripe.com/questions/common-questions-about-stripe-identity#how-verification-works). After you request access in [Payment methods settings](https://dashboard.stripe.com/settings/payment_methods), Stripe prompts you to complete the required steps. If you need help, [contact support](https://support.stripe.com/contact).

In addition to the industry and business categories listed in [Prohibited and restricted businesses](https://stripe.com/restricted-businesses), the following MCCs and business categories are prohibited or restricted from using SEPA Direct Debit.

The **MCC / ToS** column shows a *merchant category code* (A Merchant Category Code (MCC) is a four-digit number that classifies the type of goods or services a business offers) or **ToS** for a business category covered by the terms of service.

- **Prohibited**: You can’t use this payment method with these MCCs or business categories.
- **Restricted**: You might be able to use this payment method with these MCCs or business categories, but you must provide additional information when you create the account.

| MCC / ToS | Description | Type |
| --- | --- | --- |
| ToS | Sexually oriented dating websites, sexual accessories, and non-human sex toys | Prohibited |
| ToS | Payment aggregators that aren’t integrated with Stripe Connect | Prohibited |
| ToS | Marketing alcohol to people below the legal purchase age | Prohibited |
| ToS | Functional firearms, harmful ammunition, weapon components and launchers, disguised or special-opening knives, machetes, swords that aren’t replicas, pepper spray, stun guns, and nunchaku | Prohibited |
| ToS | Products intended to evade or mask drug tests, and drug purity tests or devices | Prohibited |
| ToS | First-party non-fungible token (NFT) sales | Prohibited |
| ToS | Concentration accounts | Prohibited |
| ToS | Physical products intended to circumvent rights-protection mechanisms | Prohibited |
| ToS | Non-registered nonprofit fundraising: direct accounts with a charitable purpose or with neither a charitable purpose nor a reward; connected accounts with neither a purpose nor a reward | Prohibited |
| ToS | Political organizations | Prohibited |
| ToS | Events or services that might include marijuana or cannabidiol (CBD) products | Prohibited |
| ToS | Phone unlocking services | Prohibited |
| ToS | Sale of endangered or threatened animals or plants | Prohibited |
| ToS | Content creation platforms | Restricted |
| ToS | Direct and connected accounts asking for donations rather than tips for content | Restricted |
| ToS | Direct and connected accounts soliciting tips without an underlying piece of content | Restricted |
| ToS | High-value goods, precious metals and gemstones, and cross-border sales of jewelry or low-value precious metals and gemstones | Restricted |

Stripe accounts in the following countries can accept SEPA Direct Debit payments that settle in a supported currency.

AMER: CA, MX, US

EMEA: AT, BE, BG, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GI, GR, HR, HU, IE, IT, LI, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK

APAC: AU, HK, JP, NZ, SG

Customers in the following countries can use SEPA Direct Debit.

EMEA: AT, BE, BG, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GI, GR, HR, HU, IE, IS, IT, LI, LT, LU, LV, MC, MT, NL, NO, PL, PT, RO, SE, SI, SK, SM

### Payment support
Customer location: AT, BE, BG, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GI, GR, HR, HU, IE, IS, IT, LI, LT, LU, LV, MC, MT, NL, NO, PL, PT, RO, SE, SI, SK, SM
Presentment currency: EUR
Cross-border payments: Supported
### Transaction limits 

Each SEPA Direct Debit transaction has a limit of 10,000 EUR. New users also have an initial weekly limit of 10,000 EUR, which increases as they process more SEPA Direct Debit payments. To request higher limits, [contact support](https://support.stripe.com/contact).

## Capabilities 
Recurring payments: ✓ Supported

Payment authorizations:
  ✗ Extended authorizations
  ✗ Flexible extended authorizations
  ✗ Incremental authorizations
  ✗ Decremental authorizations
  ✗ Reauthorizations

Payment captures:
  ✗ Manual capture
  ✗ Partial capture
  ✗ Multicapture
  ✗ Overcapture

Refunds:
  ✓ Full refunds
  ✓ Partial refunds
  Submission window: 180 days
  Processing time: Typically 3–4 business days

Disputes:
  ✓ Full disputes
  ✗ Partial disputes
### Refunds 

Refunds for SEPA Direct Debit must be submitted within 180 days of the original payment. Refunds typically take 3–4 business days to process. If you accidentally debit your customer, contact them immediately to help avoid a payment dispute.

You can’t cancel a SEPA Direct Debit refund. If the charge fails, Stripe cancels the pending refund because the customer’s bank account was never debited.

#### Refund process 

You initiate a full or partial refund through Stripe using the [Dashboard](https://dashboard.stripe.com/payments) or [Refunds API](https://docs.stripe.com/api/refunds/create.md). Stripe sends it as a separate credit to the customer’s bank account, not as a reversal.

The credit isn’t explicitly labeled as a refund on the customer’s bank statement. Instead, it references the original payment’s statement descriptor. Notify your customer when you issue a refund so they can identify the credit. Follow the [duplicate-credit guidelines](https://docs.stripe.com/payments/sepa-debit.md#avoid-duplicate-credits) before issuing a refund for a payment that the customer might also dispute with their bank.

#### Tracking refunds 

To check a refund’s status, open the payment in the [Dashboard](https://dashboard.stripe.com/payments) and click **View details** on the refund entry. You can also [retrieve the Refund object](https://docs.stripe.com/api/refunds/retrieve.md) and check its `status` field.

Stripe notifies you of the final status through a `refund.updated` or `refund.failed` *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) event. When a refund succeeds, the [Refund object](https://docs.stripe.com/api/refunds/object.md) status changes to `succeeded`. If the refund fails, the status changes to `failed`. If the customer was debited, Stripe returns the refund amount to your Stripe balance and you must refund the customer using another method.

#### Avoid duplicate credits 

To reduce the risk of a double credit:

- Confirm with your customer that you’re processing the refund so they don’t independently file a dispute with their bank.
- Tell your customer the expected three- to four-business-day processing time.
- Issue the refund through Stripe only after the original payment has fully settled.

> Issuing a refund doesn’t prevent a dispute from being processed. A customer can still file a dispute with their bank after receiving a refund, resulting in a double credit against you.

You can issue multiple refunds up to the original payment amount. For refund fees, see [Stripe pricing](https://stripe.com/pricing#sepa-direct-debit). Customers generally receive the funds within 5 business days.

Stripe might temporarily disable refunds for new accounts while reviewing them for fraud prevention. The review typically takes up to 2 business days.

### Disputes 

#### Dispute process 

Customers can dispute a SEPA Direct Debit payment through their bank without providing a reason for up to 8 weeks after the debit. Banks automatically honor these disputes. From 8 weeks to 13 months after the debit, customers can dispute it only as unauthorized. Stripe provides the accepted mandate to the bank on request, but the bank can still determine that the debit was unauthorized.

Stripe doesn’t publish a fixed timeframe between a customer contacting their bank and Stripe receiving or creating the dispute. When we create a dispute, we send a [charge.dispute.created](https://docs.stripe.com/api/events/types.md#event_types-charge.dispute.created) event and deduct the disputed amount and applicable fee from your Stripe balance. The fee varies based on your account’s default *settlement currency* (The settlement currency is the currency your bank account uses).

#### Dispute notifications 

To review a dispute, open the disputed payment in the [Dashboard](https://dashboard.stripe.com/disputes) and view **Dispute details**. The reported reason is also available in the `Dispute` object’s [reason](https://docs.stripe.com/api/disputes/object.md#dispute_object-reason) property, including in the object sent with the [charge.dispute.created](https://docs.stripe.com/api/events/types.md#event_types-charge.dispute.created) event. This property identifies the reported reason category, not necessarily a detailed explanation from the customer. [Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) before acting on events.

Reason information varies by country. For example, disputed payments in Germany don’t provide additional reason information for privacy reasons.

#### Responding to disputes 

You can’t submit evidence or counter a SEPA Direct Debit dispute through the Dashboard or [Disputes API](https://docs.stripe.com/api/disputes.md). There isn’t a merchant appeal stage for these payment disputes. Contact your customer directly if you want to resolve the situation.

There is no merchant evidence-response deadline because there is no merchant evidence-submission stage for disputes visible to you.

#### Dispute outcomes 

The bank’s dispute decision is final and non-appealable. If you reach an arrangement with your customer and they agree to return the funds, they must make a new payment. The dispute fee isn’t refunded.

A dispute involving a multi-use mandate might deactivate the mandate. After a dispute, check the mandate’s status and collect new mandate acceptance if it’s inactive.

> If you proactively issue a refund while the customer’s bank initiates a dispute, the customer might receive two credits for the same transaction. Follow the [refund guidelines](https://docs.stripe.com/payments/sepa-debit.md#refunds) to reduce this risk.

### Mandates 

Before creating a SEPA Direct Debit payment, collect the customer’s acceptance of a mandate that authorizes Stripe to debit their account on your behalf. The mandate can authorize a one-time or recurring debit.

#### What customers authorize 

By accepting the mandate, the customer authorizes your business and Stripe to send debit instructions to their bank. They also authorize their bank to debit the account according to those instructions. The customer’s refund rights remain subject to their agreement with their bank.

#### Collect mandates 

Checkout and the Payment Element automatically display the required mandate terms and record the customer’s acceptance. If you build a custom payment flow, display the current approved SEPA authorization language before confirming the payment:

Display the following standard authorization text for your customer to implicitly sign the mandate.

Replace *Rocket Rides* with your company name.

#### de

Durch Angabe Ihrer Zahlungsinformationen und der Bestätigung der vorliegenden Zahlung ermächtigen Sie (A)  und Stripe, unseren Zahlungsdienstleister, Ihrem Kreditinstitut Anweisungen zur Belastung Ihres Kontos zu erteilen, und (B) Ihr Kreditinstitut, Ihr Konto gemäß diesen Anweisungen zu belasten. Im Rahmen Ihrer Rechte haben Sie, entsprechend den Vertragsbedingungen mit Ihrem Kreditinstitut, Anspruch auf eine Rückerstattung von Ihrem Kreditinstitut. Eine Rückerstattung muss innerhalb von 8 Wochen ab dem Tag, an dem Ihr Konto belastet wurde, geltend gemacht werden. Eine Erläuterung Ihrer Rechte können Sie von Ihrem Kreditinstitut anfordern. Sie erklären sich einverstanden, Benachrichtigungen über künftige Belastungen bis spätestens 2 Tage vor dem Buchungsdatum zu erhalten.

#### en

By providing your payment information and confirming this payment, you authorise (A)  and Stripe, our payment service provider, to send instructions to your bank to debit your account and (B) your bank to debit your account in accordance with those instructions. As part of your rights, you’re entitled to a refund from your bank under the terms and conditions of your agreement with your bank. A refund must be claimed within 8 weeks starting from the date on which your account was debited. Your rights are explained in a statement that you can obtain from your bank. You agree to receive notifications for future debits up to 2 days before they occur.

#### es

Al proporcionar sus datos de pago y confirmar este pago, usted autoriza a (A)  y Stripe, nuestro proveedor de servicios de pago, a enviar instrucciones a su banco para realizar un débito en su cuenta y (B) a su banco a realizar un cargo en su cuenta de conformidad con dichas instrucciones. Como parte de sus derechos, usted tiene derecho a un reembolso de su banco conforme a los términos y condiciones del contrato con su banco. El reembolso debe reclamarse en un plazo de 8 semanas a partir de la fecha en la que se haya efectuado el cargo en su cuenta. Sus derechos se explican en un extracto que puede obtener en su banco. Usted acepta recibir notificaciones de futuros débitos hasta 2 días antes de que se produzcan.

#### fi

Antamalla maksutiedot ja vahvistamalla tämän maksun, valtuutat (A)  ja Stripen, maksupalveluntarjoajamme, lähettämään ohjeet pankille tilisi veloittamiseksi ja (B) pankkisi veloittamaan tiliäsi kyseisten ohjeiden mukaisesti. Oikeuksiesi mukaisesti olet oikeutettu maksun palautukseen pankilta, kuten heidän kanssaan tekemässäsi sopimuksessa ja sen ehdoissa on kuvattu. Maksun palautus on lunastettava 8 viikon aikana alkaen päivästä, jolloin tiliäsi veloitettiin. Oikeutesi on selitetty pankilta saatavissa olevassa lausunnossa. Hyväksyt vastaanottamaan ilmoituksia tulevista veloituksista jopa kaksi päivää ennen niiden tapahtumista.

#### fr

En fournissant vos informations de paiement et en confirmant ce paiement, vous autorisez (A)  et Stripe, notre prestataire de services de paiement et/ou PPRO, son prestataire de services local, à envoyer des instructions à votre banque pour débiter votre compte et (B) votre banque à débiter votre compte conformément à ces instructions. Vous avez, entre autres, le droit de vous faire rembourser par votre banque selon les modalités et conditions du contrat conclu avec votre banque. La demande de remboursement doit être soumise dans un délai de 8 semaines à compter de la date à laquelle votre compte a été débité. Vos droits sont expliqués dans une déclaration disponible auprès de votre banque. Vous acceptez de recevoir des notifications des débits à venir dans les 2 jours précédant leur réalisation.

#### it

Fornendo i dati di pagamento e confermando il pagamento, l’utente autorizza (A)  e Stripe, il fornitore del servizio di pagamento locale, a inviare alla sua banca le istruzioni per eseguire addebiti sul suo conto e (B) la sua banca a effettuare addebiti conformemente a tali istruzioni. L’utente, fra le altre cose, ha diritto a un rimborso dalla banca, in base a termini e condizioni dell’accordo sottoscritto con l’istituto. Il rimborso va richiesto entro otto settimane dalla data dell’addebito sul conto. I diritti dell’utente sono illustrati in una comunicazione riepilogativa che è possibile richiedere alla banca. L’utente accetta di ricevere notifiche per i futuri addebiti fino a due giorni prima che vengano effettuati.

#### nl

Door je betaalgegevens door te geven en deze betaling te bevestigen, geef je (A)  en Stripe, onze betaaldienst, toestemming om instructies naar je bank te verzenden om het bedrag van je rekening af te schrijven, en (B) geef je je bank toestemming om het bedrag van je rekening af te schrijven conform deze aanwijzingen. Als onderdeel van je rechten kom je in aanmerking voor een terugbetaling van je bank conform de voorwaarden van je overeenkomst met de bank. Je moet terugbetalingen binnen acht weken claimen vanaf de datum waarop het bedrag is afgeschreven van je rekening. Je rechten worden toegelicht in een overzicht dat je bij de bank kunt opvragen. Je gaat ermee akkoord meldingen te ontvangen voor toekomstige afschrijvingen tot twee dagen voordat deze plaatsvinden.

​​Setting up a payment method or confirming a PaymentIntent creates the accepted mandate. As the customer has implicitly signed the mandate, you must communicate these terms in your form or through email.

See [Accept a SEPA Direct Debit payment](https://docs.stripe.com/payments/sepa-debit/accept-a-payment.md) for collection requirements.

#### Manage mandates 

Retrieve the mandate ID from [Charge.payment_method_details.sepa_debit.mandate](https://docs.stripe.com/api/charges/object.md#charge_object-payment_method_details-sepa_debit-mandate), then use it to [retrieve the Mandate](https://docs.stripe.com/api/mandates/retrieve.md). Mandate details aren’t available in the Dashboard.

#### Cancel mandates 

Customers can revoke a mandate by contacting you or their bank. Revoking a mandate prevents future debits. Stripe learns about a bank-side revocation when a payment attempt fails. Stripe then marks the mandate as inactive and sends a `mandate.updated` *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) event.

To prevent future use of the payment method, detach the `PaymentMethod` from the `Customer` in the Dashboard or with the [PaymentMethods API](https://docs.stripe.com/api/payment_methods/detach.md). Future payments require a new mandate.

### Failed payments 

SEPA Direct Debit payments can fail because of insufficient funds, closed or restricted accounts, invalid bank details, revoked or missing authorization, or bank processing errors. Most failures occur within 6 business days after initiation. In rare cases, a payment can fail later and appear as a [dispute](https://docs.stripe.com/payments/sepa-debit.md#disputed-payments).

> Wait at least 6 business days before treating a SEPA Direct Debit payment as successful.

Use `Charge.failure_code` and `Charge.failure_message` to determine why a payment failed. If the payment fails after a delay, Stripe immediately deducts the payment amount from your Stripe balance.

| Failure code | Explanation | Next step |
| --- | --- | --- |
| `refer_to_customer` | The bank didn’t provide a detailed reason. | Contact the customer for more information. |
| `insufficient_funds` | The account lacks sufficient funds. | Ask the customer to fund the account, then retry. |
| `debit_disputed` | The customer asked their bank to refund the payment. | Resolve the dispute with the customer before retrying. |
| `authorization_revoked` | The customer revoked authorization. | Collect a new mandate before retrying. |
| `debit_not_authorized` | The debit has no authorized mandate. | Collect a new mandate before retrying. |
| `account_closed` | The bank account is closed. | Collect new account details. |
| `bank_account_restricted` | The bank or customer blocked Direct Debits. | Ask the customer to resolve the restriction before retrying. |
| `debit_authorization_not_match` | Mandate information is missing or incorrect. | Collect a new mandate before retrying. |
| `recipient_deceased` | The mandate might belong to a deceased account holder. | Verify the customer’s status before proceeding. |
| `branch_does_not_exist` | The bank branch associated with the IBAN doesn’t exist. | Collect new bank details. |
| `incorrect_account_holder_name` | Account holder information is missing or incorrect. | Collect a new mandate using the name and address on the bank account. |
| `invalid_account_number` | The IBAN is incorrect. | Collect corrected bank details. |
| `generic_could_not_process` | Stripe can’t identify a specific failure reason. | [Contact support](https://support.stripe.com/contact). |

## Stripe product support 
Checkout UIs:
  ✓ Full page (Recommended)
  ✓ Payment Links
  ✓ Embedded form
  ✓ Payment Element
  ✗ Express Checkout Element
  ✗ Payment Method Messaging Element
  ✓ In-app payments

APIs:
  ✓ Checkout Sessions (Recommended)
  ✓ Payment Intents
  ✓ Payment Intents with setup_future_usage
  ✓ Setup Intents
  ✗ Off-session payments (Private preview)

Billing:
  ✓ Subscriptions
  ✓ Invoicing
  ✓ Customer Portal

Additional products:
  ✗ Managed Payments
  ✓ Radar
  ✗ Terminal
  ✓ Connect
### Integration guides 

Use one of these guides to integrate SEPA Direct Debit:

- [Accept a SEPA Direct Debit payment](https://docs.stripe.com/payments/sepa-debit/accept-a-payment.md)
- [Save SEPA Direct Debit details for future payments](https://docs.stripe.com/payments/sepa-debit/set-up-payment.md)
- [Use Checkout](https://docs.stripe.com/checkout/quickstart.md)
- [Elements quickstart](https://docs.stripe.com/payments/quickstart.md)
- [Use Invoicing](https://docs.stripe.com/invoicing/no-code-guide.md)
- [Use Payment Links](https://docs.stripe.com/payment-links.md)
- [Use Subscriptions](https://docs.stripe.com/billing/subscriptions/overview.md)

### Fraud protection 

[Stripe Radar](https://stripe.com/radar) provides fraud protection for SEPA Direct Debit without additional development. Radar screens SEPA Direct Debit transactions in real time. Radar is on by default for [supported payment methods](https://docs.stripe.com/radar/supported-payment-methods.md).

### Billing retries 

Enable [Direct Debit retries](https://docs.stripe.com/billing/revenue-recovery/smart-retries.md#direct-debit-retries) to have Stripe automatically retry failed Direct Debit payments caused by insufficient funds. You can turn on retries for [recurring subscription invoices](https://dashboard.stripe.com/revenue_recovery/retries), [one-off invoices](https://dashboard.stripe.com/settings/billing/invoices/general), or both.

Stripe can automatically retry each failed SEPA Direct Debit payment a maximum of 2 times, no more than 30 days after the original payment attempt. These limits differ from card retries because SEPA Direct Debit payments are asynchronous and can take several business days to complete.

Debit failure fees aren’t charged for retry attempts that we initiate automatically.

## Timing 

With SEPA Direct Debit, it can take several business days for funds to become available in your Stripe balance. The number of business days it takes for funds to become available is called the settlement timing. Payments are generally submitted on the same day that they’re created, but are processed on the following business day if they’re created on a non-business day or after the cutoff time.

You can access the `expected_debit_date` for SEPA Direct Debit under [payment_method_details](https://docs.stripe.com/api/charges/object.md#charge_object-payment_method_details) for [Charges](https://docs.stripe.com/api/charges/object.md). This is an estimated date of when the funds might be debited. This estimate isn’t guaranteed and the actual date might vary. This information is available in API responses and in [charge.updated](https://docs.stripe.com/api/events/types.md#event_types-charge.updated), [charge.succeeded](https://docs.stripe.com/api/events/types.md#event_types-charge.succeeded), and [charge.failed](https://docs.stripe.com/api/events/types.md#event_types-charge.failed) webhook events when the debit date can be determined.

The following table describes the settlement timings for SEPA Direct Debit payments that Stripe offers. `T+x` refers to `x` business days after submission, which might differ from the payment creation date.

| Settlement type | Payment Success | Funds Available | Cutoff time |
| --- | --- | --- | --- |
| Standard Settlement | T+6 at 00:00 UTC | T+6 at 00:00 UTC | 10:30 CET |

## Debit notification emails 

The [SEPA Direct Debit rulebook](https://www.europeanpaymentscouncil.eu/index.cfm/sepa-direct-debit/sepa-direct-debit-core-scheme-sdd-core) requires you to notify customers each time you debit their account. By default, Stripe sends these notifications automatically. If you use the Stripe [Creditor ID](https://docs.stripe.com/payments/sepa-debit.md#creditor-identifiers-creditor-id), Stripe always sends the notifications.

If you send custom notifications:

- Turn off Stripe emails in [Dashboard email settings](https://dashboard.stripe.com/account/emails). If you use the Sources API, configure notifications with [mandate.notification_method](https://docs.stripe.com/api/sources/update.md#update_source-mandate-notification_method).
- Use the [payment_intent.processing](https://docs.stripe.com/api/events/types.md#event_types-payment_intent.processing) event to trigger each debit initiation email.
- Include the bank account’s last 4 digits, mandate reference, debit amount, SEPA Creditor ID, and your contact information.

The standard notification period is at least 14 calendar days before the debit. SEPA allows a shorter period if the mandate specifies the notification timing. Stripe allows you to notify customers as late as 2 calendar days before future debits, including when you create the payment. For recurring debits of the same amount, a single notification can include multiple upcoming debit dates.

## Creditor identifiers 

A SEPA Creditor Identifier identifies the business requesting a debit. By default, Stripe accounts use a Stripe Creditor ID. If your business is based in the EU, using your own Creditor ID can help customers recognize debits and reduce disputes. Configure your Creditor ID in [Payment methods settings](https://dashboard.stripe.com/settings/payment_methods).

> After collecting live SEPA Direct Debit payments, you can’t change your Creditor ID in the Dashboard. [Contact support](https://support.stripe.com/contact) for help migrating to another Creditor ID.

## Customer experience 

#### 1. Select SEPA Direct Debit

The customer selects SEPA Direct Debit at checkout.

#### 2. Provide bank details

The customer enters their name and IBAN, then accepts a mandate authorizing the debit.

#### 3. Payment submitted

Stripe submits the debit for processing. The business updates the customer after Stripe reports that the payment succeeded or failed.

### Authorization and payment confirmation 

In the standard flow on desktop and mobile browsers, customers enter their bank details and accept the SEPA Direct Debit mandate on your page with the Payment Element or on Stripe’s page with hosted Checkout. Neither flow requires a redirect to a bank’s website or app.

After submission, show the payment as processing. A return to your site neither authorizes the debit nor confirms payment success. Use [webhooks](https://docs.stripe.com/payments/payment-intents/verifying-status.md#webhooks) to update the customer when Stripe [later reports](https://docs.stripe.com/payments/sepa-debit.md#timing) success or failure.

Stripe sends a [debit notification email](https://docs.stripe.com/payments/sepa-debit.md#debit-notification-emails) for each debit by default, and always sends it when you use Stripe’s Creditor ID. A debit notification isn’t a payment-success receipt.

### Transaction identifiers 

Customers identify a SEPA Direct Debit payment on their bank statement by its Creditor Name. Stripe selects the name in the following order:

1. Your business or legal entity name
2. Your account-level [statement descriptor](https://docs.stripe.com/get-started/account/statement-descriptors.md)
3. A default Stripe name

Set a recognizable account-level statement descriptor to help customers identify payments and reduce disputes. Banks might format the displayed value differently.

For Connect direct charges, the connected account’s Creditor ID and available business name or statement descriptor take precedence. Destination charges and separate charges and transfers use the platform’s values unless `on_behalf_of` designates the connected account as the settlement merchant. See [Enable SEPA Direct Debit](https://docs.stripe.com/payments/sepa-debit.md#enable-sepa-debit) for Connect setup.

## Enable SEPA Direct Debit 

If you use Stripe front-end products, enable SEPA Direct Debit in your [payment method settings](https://dashboard.stripe.com/settings/payment_methods). Stripe automatically determines which payment methods are most relevant to each customer.

If your integration lists payment methods manually, learn how to [configure SEPA Direct Debit as a payment method](https://docs.stripe.com/payments/sepa-debit/accept-a-payment.md).

### Connect integrations

To use SEPA Direct Debit with Connect, enable it on your platform, then [request](https://docs.stripe.com/connect/account-capabilities.md#requesting-unrequesting) the `sepa_debit_payments` capability for each connected account.

#### Mandates and on_behalf_of 

Collect a separate mandate for each connected account that you process destination charges [on behalf of](https://docs.stripe.com/connect/charges.md#on_behalf_of). The connected account is the settlement merchant for these payments.

You can’t clone SEPA Direct Debit payment methods or their mandates to connected accounts for destination charges. To collect new mandate acceptance from the customer, create a new `PaymentIntent` or `SetupIntent` with `on_behalf_of` set to the connected account.
