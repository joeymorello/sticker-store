# Architecture Overview

## High-Level Flow

```
Artist Assets
    |
    v
Intake / Validation
  - File format check (PNG, SVG; min 300 DPI for print)
  - Color profile validation (sRGB)
  - Dimension check per product template
    |
    v
Product Builder
  - Generate mockups via Printful Mockup Generator API
  - Build product listing metadata (title, description, tags, pricing)
  - Create variant matrix (size x finish)
    |
    v
Shopify Catalog
  - Push product via Shopify Admin API
  - Attach images, variants, inventory policy
  - Assign collections and tags
    |
    v
POD Integration (Printful)
  - Shopify-Printful sync via native app
  - Order auto-forwarded on checkout completion
  - Print file mapped to Printful product template
    |
    v
Automated Fulfillment
  - Printful prints, packs, ships
  - Tracking number pushed back to Shopify order
  - Fulfillment status updated automatically
    |
    v
Customer Notifications
  - Shopify transactional emails: order confirmation, shipping, delivery
  - Custom post-purchase email (review request, reorder nudge)
    |
    v
Support Triage
  - Inbound via support email
  - AI drafts response using order context + policy docs
  - Human reviews and sends (exceptions escalated)
    |
    v
Analytics
  - Shopify Analytics: revenue, conversion, AOV, top products
  - GA4: traffic sources, funnel behavior, audience segments
  - Weekly review cadence
```

## Core Systems

| System | Provider | Role |
|--------|----------|------|
| Commerce | Shopify (Basic plan) | Storefront, checkout, payments, product catalog, order management |
| Fulfillment (primary) | Printful | Print-on-demand production, shipping, tracking |
| Fulfillment (fallback) | Printify | Backup POD provider for cost optimization or catalog gaps |
| Design Storage | Cloud storage (Google Drive / S3) + repo metadata | Source artwork files, print-ready exports, asset manifests |
| Automation | Internal scripts + Shopify Admin API | Product creation, mockup generation, bulk operations, inventory sync |
| Analytics | Shopify Analytics + Google Analytics 4 | Sales metrics, traffic analysis, conversion tracking |
| Support | Email + AI-assisted drafting | Customer communication with human-in-the-loop approval |

## Source of Truth by Domain

| Domain | Source of Truth | Notes |
|--------|----------------|-------|
| Products, inventory, pricing, checkout | **Shopify** | All live catalog data lives in Shopify. Scripts push to Shopify; never the reverse. |
| Production, fulfillment, shipping | **Printful** | Order production status, tracking, and shipping data originate from Printful. |
| Design metadata, workflow state | **Internal repo** | Asset manifests, product specs, and workflow status tracked in `catalog/` directory. |
| Marketing copy, brand guidelines | **Internal docs** | Brand voice, campaign plans, and evergreen copy stored in `docs/`. |
| Customer data, order history | **Shopify** | Shopify is the customer record system. No separate CRM in v1. |
| Financial reporting | **Shopify + Printful** | Shopify for revenue; Printful for COGS. Reconcile monthly. |

## v1 Principles

1. **Prefer native Shopify features.** Use Shopify's built-in theme editor, checkout, email notifications, discount engine, and analytics before reaching for third-party apps or custom code.

2. **Prefer native provider apps.** Use the official Printful Shopify app for order sync rather than building custom webhook integrations. Same principle for any future Printify integration.

3. **Lightweight scripts over heavy infrastructure.** Automation lives in simple scripts (Node.js / Python) that call Shopify Admin API and Printful API directly. No custom backend server, no database, no queue system in v1.

4. **Minimal custom backend.** The only "backend" is the scripts in `scripts/` and the config in `config/`. No hosted API, no serverless functions, no middleware layer. If we need server-side logic later, evaluate Shopify Functions or a minimal service.

5. **Ship, then optimize.** Launch with a small catalog (10-20 designs), validate demand, then invest in tooling. Avoid building infrastructure for problems we haven't confirmed exist.

6. **Human-in-the-loop for high-stakes decisions.** Refunds, legal responses, IP disputes, and artwork approval require human sign-off. AI assists but does not act autonomously on these.
