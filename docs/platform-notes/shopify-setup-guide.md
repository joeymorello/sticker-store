# Shopify Setup Guide

Step-by-step configuration for the sticker store on Shopify. Follow in order.

---

## 1. Create the Store

1. Go to [shopify.com](https://www.shopify.com) and start a free trial.
2. Enter your email, password, and store name.
3. Complete the onboarding wizard. Select "I'm selling physical products" and "Online store" as the sales channel.
4. Once in the admin dashboard, go to **Settings > Plan** and select the appropriate plan. The Basic plan is sufficient to start. Upgrade later if you need advanced reports or additional staff accounts.

---

## 2. Store Identity and Branding

### Store Details

1. Go to **Settings > Store details**.
2. Set the store name, email, and phone number (phone is optional but recommended for trust).
3. Set the store address (used for shipping calculations and legal pages).

### Brand Assets

1. Go to **Settings > Brand**.
2. Upload the primary logo (SVG or PNG, transparent background, at least 512 x 512 px).
3. Upload a square favicon (32 x 32 px minimum).
4. Set brand colors (primary, secondary, accent).
5. Choose or upload brand fonts if using a custom typeface.

### Theme

1. Go to **Online Store > Themes**.
2. Choose a theme. Dawn (free) is a solid starting point. Premium themes like Sense or Craft work well for visual product stores.
3. Customize the theme:
   - Set the homepage hero banner with a lifestyle image or collection highlight.
   - Configure the header: logo, navigation menu, announcement bar.
   - Configure the footer: navigation links, newsletter signup, social media icons, policy page links.
   - Set product page layout: image gallery on left, details on right, size variant selector, add-to-cart button.
4. Preview on mobile and desktop before publishing.

---

## 3. Custom Domain

1. Go to **Settings > Domains**.
2. Option A: Buy a domain through Shopify (auto-configured).
3. Option B: Connect an existing domain from a registrar (GoDaddy, Namecheap, Cloudflare, etc.):
   - Add a CNAME record pointing `www` to `shops.myshopify.com`.
   - Add an A record pointing `@` to `23.227.38.65`.
   - Set the custom domain as primary.
4. Enable **SSL certificates** (Shopify does this automatically; verify the padlock icon appears).

---

## 4. Payments

1. Go to **Settings > Payments**.
2. Activate **Shopify Payments** (preferred -- lowest fees, no third-party transaction fee).
   - Complete the business verification: legal name, EIN/SSN, bank account.
   - Set payout schedule (daily or weekly).
3. Enable **Shop Pay** for accelerated checkout (enabled by default with Shopify Payments).
4. Enable **PayPal Express** as a secondary payment method.
   - Connect your PayPal business account.
5. Optional: Enable **Apple Pay** and **Google Pay** (auto-enabled with Shopify Payments in supported regions).
6. Test a live transaction with a real card. Process a $1 order and refund it immediately. Confirm the charge and refund appear in both Shopify and your bank.

---

## 5. Legal Pages

1. Go to **Settings > Policies**.
2. Generate templates for each page, then customize:

### Privacy Policy
- Describe what data you collect (name, email, shipping address, payment info via Shopify Payments).
- Note that you use cookies and analytics (Google Analytics, Meta Pixel if applicable).
- State that customer payment info is processed by Shopify and is never stored on your servers.

### Refund Policy
- State that stickers are made to order and are not returnable for buyer's remorse.
- Offer free replacements for defective, damaged, or incorrect items (with photo evidence).
- Specify the refund processing time (5-10 business days).

### Shipping Policy
- Production time: 2-5 business days.
- Domestic shipping: 3-7 business days after production.
- International shipping: 7-20 business days after production.
- Note that tracking is provided for all orders.

### Terms of Service
- Standard terms covering intellectual property, limitation of liability, and governing law.
- Use Shopify's generated template as a starting point and have a lawyer review before launch.

3. Link all policy pages in the footer navigation.

---

## 6. Shipping Zones and Rates

1. Go to **Settings > Shipping and delivery**.
2. Since Printful handles fulfillment and shipping, configure Printful's shipping rates:
   - Option A: Use **Printful's real-time calculated rates** (most accurate). Requires the Printful app to be installed.
   - Option B: Create manual shipping rate profiles that approximate Printful's rates.
3. Create shipping zones:
   - **Domestic (US):** Flat rate or calculated rate.
   - **Canada:** Flat rate or calculated rate.
   - **International:** Flat rate or calculated rate. Consider whether to ship worldwide or limit to specific regions initially.
4. Optional: Offer **free shipping** above a threshold (e.g., orders over $25). Configure this as an automatic discount or a shipping rate rule.

---

## 7. Email and Notifications

### Customer Notifications

1. Go to **Settings > Notifications**.
2. Review and customize these templates:
   - **Order confirmation** -- fires immediately after purchase.
   - **Shipping confirmation** -- fires when Printful creates a shipment. Includes tracking number.
   - **Delivery update** -- optional, fires on carrier delivery scan.
   - **Abandoned cart** -- fires 1-10 hours after cart abandonment (configurable under Marketing > Automations).
3. Add your logo and brand colors to the email template header.
4. Set the "From" email to your support address (e.g., hello@yourstore.com).

### Staff Notifications

1. Under **Settings > Notifications**, configure staff notifications for:
   - New orders.
   - Fulfillment errors.
   - Low-stock alerts (not critical for POD, but useful if you add non-POD products later).

---

## 8. Apps to Install

| App | Purpose |
|-----|---------|
| **Printful** | Print-on-demand fulfillment integration. |
| **Shopify Email** | Built-in email marketing (free up to 10,000 emails/month). |
| **Judge.me** or **Loox** | Product reviews with photo uploads. |
| **Lucky Orange** or **Hotjar** | Heatmaps and session recording for UX insights. |

Install Printful first and complete integration before adding other apps.

---

## 9. Pre-Launch Testing

1. Place a test order using Shopify's Bogus Gateway (Settings > Payments > enable test mode) to verify the checkout flow without a real charge.
2. Place a real order with a live card to test the full loop: payment, Printful fulfillment trigger, tracking email.
3. Test the site on:
   - Desktop Chrome, Firefox, Safari.
   - Mobile iOS Safari, Android Chrome.
4. Run Google PageSpeed Insights on the homepage and a product page. Address any critical performance issues.
5. Verify all navigation links, policy pages, and the contact form work.

---

## Post-Setup Maintenance

- Review Shopify analytics weekly.
- Update the announcement bar for new collections or promotions.
- Keep the theme and apps updated.
- Monitor the Shopify status page during sales events.
