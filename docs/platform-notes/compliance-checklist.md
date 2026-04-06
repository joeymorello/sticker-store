# Legal and Compliance Checklist

Status key: `[ ]` = not started, `[~]` = in progress, `[x]` = complete

---

## Shopify Storefront Requirements

These are required before going live. Shopify may pause payouts or flag the store if missing.

- [ ] **Privacy Policy** - Must disclose what customer data is collected, how it is used, and how customers can request deletion. Use Shopify's policy generator as a starting point, then customize for Printful data sharing and GA4 tracking.
- [ ] **Terms of Service** - Cover: acceptance of terms, product descriptions (print-on-demand, made to order), limitation of liability, governing law (US state), dispute resolution.
- [ ] **Shipping Policy** - State: production time (2-5 business days), shipping time (3-7 business days domestic), carriers used (USPS/UPS via Printful), no guaranteed delivery dates, tracking provided via email.
- [ ] **Returns and Refund Policy** - See Returns section below. Must be linked in footer and checkout.
- [ ] **Contact Information** - Visible email address or contact form. Required by Shopify and consumer protection laws. Use the support email in store config.
- [ ] **Cookie Consent Banner** - Required for GDPR (EU visitors) and increasingly expected for US visitors. Use Shopify's native cookie banner or a lightweight app (e.g., Pandectes GDPR Compliance). Must allow opt-out of non-essential cookies (GA4, marketing pixels).
- [ ] **Business Address** - Many jurisdictions require a physical or registered agent address. Can use a PO Box or registered agent service. Must appear in Terms of Service.

---

## Etsy Requirements (Phase 2)

Prepare these before listing on Etsy. Non-compliance risks listing removal or shop suspension.

- [ ] **Production Partner Disclosure** - Etsy requires sellers using POD to disclose the production partner (Printful) in each listing. Add to the "Production partners" section in Etsy listing settings. Failure to disclose is a policy violation.
- [ ] **Listing Image Rules** - All images must accurately represent the product. No misleading mockups. At least one image should show the actual printed product (order samples). Etsy prohibits: stock photos not showing the product, images with borders/frames added digitally that misrepresent size.
- [ ] **Original Design Requirement** - All designs must be original work or properly licensed. Etsy's Handmade Policy requires the seller to be the designer. Keep proof of creation (layered source files, creation dates, process screenshots) in case of disputes.
- [ ] **Star Seller / Review Management** - Respond to messages within 24 hours to maintain Star Seller eligibility. Factor this into support workflow.

---

## Product Copy Disclaimers

Include in product descriptions or a dedicated FAQ page. These set accurate expectations and reduce support tickets.

- [ ] **Color Variation** - "Colors may vary slightly from what you see on screen due to differences in monitors and the printing process. We do our best to ensure accurate color representation."
- [ ] **Sizing Accuracy** - "Sticker dimensions are approximate and may vary by up to 1/8 inch (3mm) from the listed size due to the cut process."
- [ ] **Material Properties** - Describe material clearly: vinyl, paper, holographic, etc. Include durability notes. Example: "Our vinyl stickers are waterproof, UV-resistant, and rated for outdoor use. Paper stickers are not waterproof and best suited for indoor surfaces."
- [ ] **Application Surface** - "Stickers adhere best to clean, smooth, dry surfaces. Results may vary on textured, porous, or curved surfaces."
- [ ] **Made to Order** - "All stickers are printed to order. Please allow 2-5 business days for production before shipping."

---

## Image and Mockup Usage

- [ ] **Printful Mockup Generator** - Mockups generated via Printful's API are cleared for use on Shopify and marketing materials. Verify Printful's current terms for any restrictions on mockup use outside their platform (e.g., on Etsy or ads).
- [ ] **Lifestyle / Context Images** - If using stock backgrounds or lifestyle scenes, ensure they are licensed for commercial use. Document the license source for each stock asset.
- [ ] **Customer Photos** - If reposting customer photos (UGC), obtain written permission. Include a UGC permission request template in support docs.
- [ ] **Platform-Specific Rules** - Shopify: no restrictions on mockup style. Etsy: main listing image must show the product, not just a flat design file. Instagram/TikTok: follow platform ad policies if boosting posts.

---

## Returns and Refund Policy

Print-on-demand products are made to order, which limits return eligibility. Policy must be clear and fair.

- [ ] **Defective or Damaged Items** - Full replacement or refund. Customer must provide a photo of the defect within 14 days of delivery. Printful covers misprints and damage in transit under their guarantee.
- [ ] **Wrong Item Received** - Full replacement at no cost. Customer provides photo confirmation.
- [ ] **Buyer's Remorse / Change of Mind** - No returns accepted for made-to-order items. State this clearly: "Because stickers are printed to order, we cannot accept returns for change of mind, wrong size selected, or design preference."
- [ ] **Lost in Transit** - If tracking shows no delivery after 15 business days (domestic), reship or refund at our discretion. File claim with carrier if applicable.
- [ ] **Refund Threshold** - Orders under $10: refund without requiring item return (cost of return shipping exceeds product value). Orders over $10: evaluate case by case. Human approval required for all refunds (see Decision Log #9).
- [ ] **Policy Visibility** - Link refund policy in: site footer, checkout page, order confirmation email, and FAQ.

---

## Intellectual Property

- [ ] **Original Work Verification** - Before listing any design, confirm it is original work. No fan art, no trademarked logos, no copyrighted characters, no derivative works without a license.
- [ ] **IP Complaint Handling Process**:
  1. Receive complaint (email, Shopify DMCA notice, or Etsy IP report).
  2. Immediately remove the accused listing from all platforms (within 24 hours).
  3. Log the complaint: date, complainant, design in question, platform, claim details.
  4. Review the claim. If valid, listing stays down permanently. If disputed, consult legal counsel before counter-notice.
  5. Respond to complainant acknowledging receipt and action taken.
  6. Human approval required for all IP decisions (see Decision Log #9).
- [ ] **Proactive Checks** - Before listing, search USPTO TESS for trademark conflicts on text-based designs. Use Google reverse image search on design elements to check for prior art.
- [ ] **Record Keeping** - Maintain creation records for all designs: original layered files with metadata, timestamps, and process documentation. Store in design asset repository.

---

## Review Cadence

- **Pre-launch:** Complete all Shopify requirements (first section).
- **Monthly:** Review support tickets for policy gaps. Update disclaimers as needed.
- **Before Etsy launch:** Complete all Etsy requirements.
- **Quarterly:** Review IP complaint log. Audit active listings against current trademark/copyright landscape.
