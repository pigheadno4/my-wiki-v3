---
title: "Adyen · United States: US Debit with Intelligent Payment Routing"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/industries/markets/us-debit"
raw_files:
  - "adyen/docs/industries/markets/us-debit/2026-12-27.md"
tags: [adyen, payments, docs]
---

## Overview

Adyen’s US Debit guide explains how Intelligent Payment Routing in Adyen Uplift Optimize selects among available global and domestic networks for eligible US-issued debit and prepaid card payments online and in person. It covers activation, routing strategies, capture, network identification and reconciliation (December 27, 2026, lines 19–27, 40–59, 82–149 and 160–202).

## Key takeaways

The December 27, 2026 guide covers online and in-person integrations, including standalone terminals and mobile SDKs. Adyen supports Accel, Maestro USA, NYCE, PULSE and STAR in both channels. The card, active payment methods and payment flow determine available routes. You can balance authorization rates and costs, prioritize authorization regardless of cost, or prioritize lower costs while maintaining acceptable authorization rates (lines 35, 42–59 and 204–214).

Agree on networks and pricing with your Adyen contact. Add the agreed methods to your merchant account or store. In the Customer Area, you need the Change payment methods role. Platforms using this route apply the methods to the user’s store. For the Management API, your credential needs the Management API—Payment methods read and write role. Send one POST /merchants/{merchantId}/paymentMethodSettings per method with the required network type. Include storeIds for a platforms model setup or an in-person integration whose account structure includes stores. Countries and currencies default to US and USD (lines 36–37 and 86–115).

Adyen recommends omitting type.processingType so it can configure all transaction types and advises you to stop sending the field because it will be deprecated. The listed pos and billpay values support SALE only, while ecom supports AUTH only. Confirm the method is active before testing. Check networkProcessingMode in the setup response. For auth, you must manually capture the funds if you have not configured automatic capture for the transaction. For sale, capture happens automatically with authorization (lines 100–123).

Enable Intelligent payment routing under Uplift > Uplift settings > Optimize, choose a strategy and save. You need Merchant admin or Merchant manage Uplift optimize settings. Ask your Adyen contact to enable US Debit routing for Apple Pay or Google Pay separately. For online payments with these wallets, liability for fraudulent purchases stays with you. For wallet payments through Adyen terminals, it shifts to the issuer as usual. Eligible online Visa, Mastercard and Discover network tokens can use domestic routes with Network Token Optimization enabled. Adyen routes 3D Secure-authenticated payments through the global network (lines 37, 127–133 and 224–226).

For in-person payments, agree on application selection and PIN bypass preferences with your Adyen contact and wait for the terminal to apply the settings. Activation automatically prioritizes the US Common Debit AID for US-issued debit cards, allowing domestic or global routing. Prioritizing the Global AID restricts routing to the global network. The Common Debit AID typically requires a PIN. You can ask Support to enable PIN bypass. Without a PIN, domestic routing requires a network that permits PINless processing. Otherwise Adyen uses the global network, including when the terminal cannot obtain an online PIN. Bypass increases lost or stolen card fraud risk and can shift related chargeback liability from the issuer to you (lines 63–80 and 135–142).

In the test environment, use US Debit test card numbers online. Ask your Adyen contact for physical test cards for insertion at a terminal. These cards cannot test contactless payments. Verify that your integration recognizes selected networks in responses, webhooks and reports. Turn on Include Subvariant to receive additionalData.paymentMethodVariant in standard payment webhooks. Terminal API integrations read paymentMethod and paymentMethodVariant in PaymentResponse.Response.AdditionalResponse. Offline payments, including store-and-forward, can return uspindebit before routing is known. Never map it to a specific domestic network (lines 125, 144–149 and 160–185).

Reconciliation rules need to recognize network and wallet variants alongside Visa, Mastercard and Discover. PULSE uses pulse_pinless for online card payments and pulse for in-person card payments. Check Uplift overview for authorization rates and costs. An unexpectedly low domestic routing share among eligible transactions can indicate a payment method prioritization issue. Contact Adyen or Support for help (lines 151–158, 174–185 and 187–202).

For both channels, monitor REFUND_FAILED webhooks. A network may have rejected the refund and you may need to compensate the shopper another way. Adyen recommends referenced refunds because unreferenced refund success rates vary. PULSE has a 24-hour cancellation limit. The guide lists sales day payout with a default T+2 delay or pass-through payout, and describes authorization adjustment support as planned for 2027 (lines 218–228).

> [!info] Scope and limitations
> The December 27 guide announces future deprecation of the optional type.processingType field and advises you to stop sending it. It gives no deprecation date and does not label the payment method setup operation deprecated. Check the returned networkProcessingMode for capture requirements (lines 104–123).

## Related

- [[adyen]] · [[adyen-payments]]

## Raw Sources

- [[raw/adyen/docs/industries/markets/us-debit/2026-12-27|December 27, 2026 snapshot]]
