---
title: "Stripe Connect Analytics"
type: concept
category: technology
tags: [stripe, stripe-connect-analytics]
---

## Overview

Stripe Connect analytical data provides platforms with aggregated financial metrics across their connected accounts and charge flows through `account_financial_summary_hourly`. See [[source-stripe-data-connect-analytical-data-financial-summary#December 29, 2026 · Query Connect analytical data|Query Connect analytical data]].

Stripe Connect analytical data lets platforms query connected account attributes and lifecycle milestones in `connect_merchants` and join them to financial metrics using both platform and connected account IDs. See [[source-stripe-data-connect-analytical-data-merchants#December 29, 2026 · Query connected account data|Query connected account data]].

## December 2026 documentation

- [[source-stripe-data-connect-analytical-data-merchants#December 29, 2026 · Query connected account data|Query connected account data]] — Query Stripe’s `connect_merchants` table for connected account milestones and status, or segment active connections by configured behavior as a controlling platform.

- [[source-stripe-data-connect-analytical-data-financial-summary#December 29, 2026 · Query Connect analytical data|Query Connect analytical data]] — Stripe Connect financial summary guide for aggregating hourly metrics by month, connected account and currency or filtering the pivot to one account.
