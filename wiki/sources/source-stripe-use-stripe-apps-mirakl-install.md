---
title: "Stripe — Install the Mirakl app"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/mirakl/install"
raw_files:
  - "stripe-use-stripe-apps-mirakl-install-2026-11-07.md"
tags: [stripe, mirakl]
---

## Overview

The November 7, 2026 installation guide covered the Mirakl marketplace operator’s server requirements, Composer installation, authenticated installation check and inbound traffic restrictions. It also linked to a Docker sample.

## Key takeaways and detail locators

- The app required PHP 7.3 or later, PostgreSQL, a web server, a valid SSL or TLS certificate, Supervisord or an equivalent process manager, and Crontab or an equivalent task scheduler. Stripe recommended Nginx. (L9–L16)
- The Docker option linked to a container sample. The detailed Composer procedure instructed the operator to install Composer, obtain the app from GitHub, move it into the web server directory, install dependencies with `composer install --prefer-dist --no-dev` and configure `.env`. (L18–L36)
- The operator was to run `bin/console doctrine:migration:migrate --no-interaction` to initialize the database and check `DATABASE_URL` in `.env` if migrations failed. (L38–L42)
- The guide called for automatic worker startup and restart, periodic scheduled jobs and `public` as the web server document root. In development, operators could skip the worker and scheduler configuration steps and start workers and jobs manually as needed. (L44–L56)
- The installation check used `GET /api/mappings` over HTTPS with `accept: application/json` and the configuration-generated operator password in `X-AUTH-TOKEN`. The expected result was HTTP `200` with an empty payload. (L58–L68)
- Stripe instructed operators to restrict all inbound traffic to the plugin except for three internally protected endpoints. Other endpoints were unsafe to expose unless protected by a strong `OPERATOR_PASSWORD`. (L70–L80)
  - `/api/public/onboarding/refresh` let Stripe redirect a seller to obtain a replacement for an expired onboarding link. (L74)
  - `/api/public/webhook/operator` received Stripe payment updates so the app could map a payment to a Mirakl order. (L76)
  - `/api/public/webhook/sellers` received Stripe account updates so the app could synchronize the seller’s status. (L78)

## Related

- [[stripe]]
- [[stripe-mirakl]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-mirakl-install-2026-11-07|use-stripe-apps/mirakl/install · 2026-11-07]]
