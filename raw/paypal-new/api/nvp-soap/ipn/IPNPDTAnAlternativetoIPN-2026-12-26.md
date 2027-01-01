<!-- Source URL: https://developer.paypal.com/api/nvp-soap/ipn/IPNPDTAnAlternativetoIPN.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Payment Data Transfer (PDT) - An alternative to IPN
badges:
  - type: neutral
    text: API
---

# Payment Data Transfer (PDT) - An alternative to IPN (/api/nvp-soap/ipn/IPNPDTAnAlternativetoIPN)



> **Note:** **Important:** NVP/SOAP is a legacy integration method. We accept new integrations and support existing integrations, but there are newer solutions. If you're starting an integration, [we recommend our latest solutions](/).

PayPal's PDT system sends order confirmations to merchant sites that use PayPal payments buttons ([PayPal Payments Standard](/checkout)) and lets them authenticate this information. Such sites can then display this data locally in an order confirmation page.

## When to use PDT? [#when-to-use-pdt]

IPN provides the same capabilities described above. So, when should you choose PDT instead of IPN?

With PDT, your site is notified *immediately* when a customer completes payment. With IPN, however, there is a material lag between the time a customer completes payment and the time your site receives notification of this event.

So, use PDT if your site includes a feature that requires immediate payment notification.

For example, consider a digital music store. With PDT, this store can let customers download their purchases right away since PDT sends order confirmations immediately. With IPN, such immediate order fulfillment is not possible.

## Advantages of IPN [#advantages-of-ipn]

PDT has a major weakness: it sends order confirmations once and only once. As a result, when PDT sends a confirmation, your site *must* be running; otherwise, it will never receive the message.

With IPN, in contrast, delivery of order confirmations is virtually guaranteed since IPN resends a confirmation until your site acknowledges receipt. For this reason, PayPal recommends that you implement IPN rather than PDT.

Another advantage of IPN is that it sends many types of notifications, while PDT sends just order confirmations. So, using IPN, your site can receive, for example, chargeback notifications as well as order confirmations.

> **Note:** **Note:** If your site must be notified of payments immediately, you can implement *both* IPN and PDT. However, if you do, your site will receive two order confirmations for each sale. As a result, you must be careful to take action (say, ship a product) on just one copy of a given confirmation message.

For more information on implementing PDT, see the [Payment Data Transfer](/api/nvp-soap/payment-data-transfer/) page.
