# Printful Integration Guide

How to set up Printful as the print-on-demand fulfillment provider, connect it to Shopify, create products, and run test orders.

---

## 1. Account Setup

1. Go to [printful.com](https://www.printful.com) and create an account.
2. Complete your profile: business name, address, contact email.
3. Add a billing method under **Billing > Payment methods**. Printful charges per order when a customer purchases; there is no monthly fee.
4. Set your default return address (used if a package is undeliverable).

---

## 2. Connect to Shopify

1. In Printful, go to **Stores > Add store > Shopify**.
2. Enter your Shopify store URL (e.g., `yourstore.myshopify.com`).
3. Approve the permissions prompt in Shopify. Printful needs access to products, orders, and fulfillment.
4. Once connected, Printful will appear under **Shopify Admin > Settings > Apps and sales channels**.
5. Verify the connection: go to Printful dashboard and confirm the store shows as "Connected" with a green status.

---

## 3. Auto-Fulfillment Settings

1. In Printful, go to **Settings > Stores > [Your Store] > Order settings**.
2. Enable **Auto-fulfill orders**. This means when a customer pays on Shopify, Printful automatically begins production without manual approval.
3. Set **Order hold period** to 1 hour (gives you a window to catch and cancel erroneous orders before production starts).
4. Enable **Auto-sync tracking numbers**. When Printful ships an order, the tracking number is pushed back to Shopify, triggering the shipping confirmation email.
5. Configure **Shipping notification preference**: let Shopify send the notification (not Printful) to keep branding consistent.

### Important Settings

| Setting | Recommended Value |
|---------|-------------------|
| Auto-fulfill | Enabled |
| Order hold | 1 hour |
| Tracking sync | Enabled |
| Shipping notification sender | Shopify |
| Packing slip | Custom (add your logo and a thank-you message) |

---

## 4. Custom Packing Slip

1. Go to **Settings > Stores > [Your Store] > Packing slip**.
2. Upload your store logo.
3. Add a custom message (e.g., "Thanks for your order! Share your stickers with us @yourstore").
4. Add your support email and return policy URL.
5. Preview and save.

---

## 5. Sample Product Creation

Create one product of each type to validate the setup.

### Die-Cut Sticker

1. In Printful, go to **Product templates > Stickers > Die-cut sticker**.
2. Upload the print-ready PNG (transparent background, 300+ DPI).
3. Set available sizes (e.g., 3", 4", 5.5"). Printful auto-generates a contour cut path from the transparent edges.
4. Preview the cut path in the mockup tool. If it looks wrong (too tight, includes stray pixels), fix the artwork and re-upload.
5. Set the retail price for each size. Ensure your margin covers Printful's base cost + shipping contribution + profit target.
6. Sync the product to Shopify. Verify it appears in the Shopify product list with correct variants and prices.

### Kiss-Cut Sticker

1. Select **Stickers > Kiss-cut sticker** in Printful.
2. Upload the print-ready PNG. The sticker will be kiss-cut on a square or rectangular backing.
3. Set sizes and pricing.
4. Sync to Shopify.

### Sticker Sheet

1. Select **Stickers > Sticker sheet** in Printful.
2. Upload a sheet layout file with multiple designs arranged on a single page.
3. The sheet is kiss-cut so each individual sticker can be peeled off.
4. Set pricing (typically higher margin since the perceived value is greater).
5. Sync to Shopify.

---

## 6. Pricing Strategy

Calculate pricing using this formula:

```
Retail Price = Printful Base Cost + Shipping Contribution + Profit Margin
```

| Component | Guideline |
|-----------|-----------|
| Printful base cost | Check Printful's pricing page for each product/size. |
| Shipping contribution | If offering free shipping, bake the average shipping cost into the retail price. |
| Profit margin | Target 40-60% gross margin. Stickers are impulse buys; price competitively but do not race to the bottom. |

Example for a 3" die-cut sticker:
- Printful cost: $3.95
- Avg shipping (baked in): $1.00
- Target margin: 50%
- Retail price: ($3.95 + $1.00) / 0.50 = ~$9.90, round to $9.99

---

## 7. Test Orders

### Printful Sample Order (Discounted)

1. In Printful, go to **Orders > Order samples**.
2. Select the products you want to test (one of each type).
3. Printful provides a 20% discount and free shipping on sample orders (up to 3 per product per month).
4. Ship samples to yourself.

### Live Test Order (Full Flow)

1. Place a real order through your Shopify storefront using a live payment method.
2. Verify the order appears in Shopify and flows to Printful automatically.
3. Monitor the order through production and shipping.
4. When the tracking number is generated, confirm it appears in Shopify and the customer notification email fires.
5. When the package arrives, inspect it against the quality checklist below.

---

## 8. Quality Review

When samples arrive, evaluate:

- [ ] **Print quality:** Colors match the digital file within reasonable tolerance. No banding, smudging, or white edges.
- [ ] **Cut accuracy:** Die-cut follows the design outline. No artwork is clipped. Kiss-cut peels cleanly.
- [ ] **Material feel:** Vinyl is sturdy, not flimsy. Finish (matte/glossy) matches the listing description.
- [ ] **Adhesive strength:** Sticker adheres firmly to test surfaces (laptop lid, water bottle, notebook). Does not peel at corners within 48 hours.
- [ ] **Packaging:** Sticker arrives flat in a rigid mailer. No bends or creases.
- [ ] **Packing slip:** Custom branding and message are present and legible.

Document results with photos. If any item fails, adjust the artwork or contact Printful support before listing the product.

---

## 9. Ongoing Monitoring

- Check Printful's dashboard daily for fulfillment errors or held orders.
- Monitor average production time. If it creeps above 5 business days consistently, investigate or consider a fallback provider.
- Re-order samples quarterly to spot any changes in print quality or materials.

---

## 10. Fallback to Printify -- Decision Rules

Printify is the backup fulfillment provider. Switch to Printify (partially or fully) if any of the following occur:

| Trigger | Threshold | Action |
|---------|-----------|--------|
| Production delays | Average production time exceeds 7 business days for 2+ consecutive weeks. | Route new orders to Printify. |
| Quality defects | Defect/reprint rate exceeds 10% of orders in a rolling 30-day window. | Escalate to Printful support. If unresolved within 2 weeks, migrate affected products to Printify. |
| Cost increase | Printful raises base prices by more than 15% without quality improvement. | Price-compare with Printify. Migrate if Printify offers comparable quality at lower cost. |
| Product unavailability | A product type (e.g., holographic stickers) is discontinued by Printful. | Source from Printify or another provider immediately. |
| Platform outage | Printful's API or dashboard is down for more than 24 hours during a business day. | Temporarily route orders to Printify. |

### How to Migrate a Product

1. Create the equivalent product in Printify using the same artwork files.
2. Order a sample from Printify and compare quality side by side with Printful.
3. If quality is acceptable, update the Shopify product to use Printify as the fulfillment service.
4. Keep the Printful product template archived in case you need to switch back.
5. Monitor the first 10 Printify orders closely for quality and delivery time.

### Dual-Provider Strategy

For critical products (best sellers), consider maintaining active templates on both Printful and Printify. This lets you reroute orders within hours if one provider has issues. The overhead is minimal since there is no monthly cost for either platform.
