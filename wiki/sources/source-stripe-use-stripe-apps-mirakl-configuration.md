---
title: "Stripe — Configure the Mirakl app"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/mirakl/configuration"
raw_files:
  - "stripe-use-stripe-apps-mirakl-configuration-2026-11-07.md"
tags: [stripe, mirakl]
---

## Overview

The November 7, 2026 guide described how a marketplace operator prepares the Mirakl app’s configuration file before installation, covering credentials, seller onboarding, payment settings and technical alerts. Operators could start by copying the sample file and renaming it to `.env` (L5–L9).

## Key takeaways and detail locators

- The guide called for generating `APP_SECRET` and `OPERATOR_PASSWORD`. Callers had to send the operator password in the `X-AUTH-TOKEN` header to secure requests to the plugin API. `STRIPE_CLIENT_SECRET` took a Stripe API secret key. Restricted keys were unsupported. `MIRAKL_API_KEY` took a Mirakl operator key. Stripe recommended a dedicated Stripe API key and a dedicated Mirakl operator for the plugin (L17–L23).
- After sellers completed Stripe account creation, the plugin redirected them to `REDIRECT_ONBOARDING`, which defaulted to `$MIRAKL_HOST_NAME/mmp/shop/account/shop`. The operator had to create a `Link` field in Mirakl’s shop settings with read-only shop permissions and `Required field` set to `No`. Its code had to match `MIRAKL_CUSTOM_FIELD_CODE`, which defaulted to `stripe-url` (L31–L35, L53–L68).
- The guide specified two webhook destinations on the plugin host, each with a selectable Stripe API version. For **Connected accounts**, it directed `account.updated` to `/api/public/webhook/sellers` and assigned the endpoint secret to `STRIPE_SELLERS_WEBHOOK_SECRET` (L32–L34, L37–L51). For **Your account**, it directed `charge.succeeded` and `charge.updated` to `/api/public/webhook/operator` and assigned that secret to `STRIPE_OPERATOR_WEBHOOK_SECRET` (L81–L97).
- The Charge metadata key for the Mirakl commercial order ID defaulted to `mirakl_commercial_order_id`. Separate switches for product and service order splits and refunds all defaulted to `false`. The guide printed the service split switch as `NABLE_SERVICE_PAYMENT_SPLIT` (L76–L80).
- `MAILER_DSN` defaulted to `smtp://null`, disabling email. Configuring the mailer required a recipient in `TECHNICAL_ALERT_EMAIL` and a sender in `TECHNICAL_ALERT_EMAIL_FROM`. An empty `OPERATOR_NOTIFICATION_URL` disabled plugin notifications by default (L105–L108).
- `MAIL_ON_NOTIFICATION_ENDPOINT_DOWN` defaulted to `true` for a configured notification URL that was unavailable or returned an error. The email alert cooldown defaulted to `10`, with `0` disabling throttling. Its maximum depended on the notification worker’s maximum lifetime, which defaulted to `3600`. The guide gave no time unit (L109–L110).

## Related

- [[stripe]]
- [[stripe-mirakl]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-mirakl-configuration-2026-11-07|use-stripe-apps/mirakl/configuration · 2026-11-07]]
