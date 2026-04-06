# Customer Support SOP

Standard operating procedures for handling customer inquiries. Follow these workflows exactly. When in doubt, escalate.

---

## General Principles

- Respond to all inquiries within 24 hours (business days).
- Be honest about production and shipping timelines. Under-promise, over-deliver.
- Always check the order status in Shopify and Printful before replying.
- Use canned responses as starting points (see `templates/support/canned-responses.md`), then personalize.

---

## AI Usage Rules (Human-in-the-Loop)

### AI May

- Draft response text for a human to review and send.
- Generate product descriptions, FAQ copy, and marketing text.
- Flag anomalies in order data (unusual quantities, repeated failed payments, duplicate addresses).
- Summarize a customer conversation thread for faster handoff.
- Suggest the applicable workflow from this SOP based on message content.

### AI May NOT

- Issue refunds above $10 without explicit human approval.
- Alter product pricing, discount codes, or shipping rates.
- Publish artwork or product listings that have not been reviewed by a human.
- Respond to legal threats, intellectual property complaints, or DMCA takedown requests.
- Access or share customer payment details.
- Close a complaint ticket without human sign-off.

Any action outside the "AI May" list requires a human decision-maker.

---

## Workflow 1: Where Is My Order?

**Trigger:** Customer asks about order status, shipping time, or tracking.

1. Look up the order in Shopify by order number or customer email.
2. Check fulfillment status:
   - **Unfulfilled / In production:** Explain that the item is being printed. Typical production time is 2-5 business days. Provide the expected ship date if available in Printful.
   - **Shipped:** Provide the tracking number and carrier link. Note that tracking may take 24-48 hours to update after the label is created.
   - **Delivered:** Confirm delivery per the carrier. Ask the customer to check with household members or neighbors. If they insist it was not received, escalate to Workflow 6 (Escalation).
3. If the order is overdue (shipped more than 10 business days ago for domestic, 20 for international):
   - File a lost package inquiry with the carrier.
   - Offer to reship the order at no cost. Process the reship through Printful.

**Response template:** `order-status-update`

---

## Workflow 2: Damaged Item

**Trigger:** Customer reports a sticker arrived damaged, bent, or with print defects.

1. Ask the customer for a photo of the damage (required for Printful claims).
2. Once the photo is received:
   - If the damage is clearly a fulfillment or shipping issue (bent, scratched, smudged print, wrong cut), approve a free replacement immediately.
   - File a reprint request in Printful with the photo attached.
3. Send the customer confirmation that a replacement is on its way.
4. If the customer requests a refund instead of a replacement:
   - Refunds up to $10: approve and process.
   - Refunds above $10: escalate to the store owner for approval.

**Response template:** `damaged-item-replacement`

---

## Workflow 3: Incorrect Item

**Trigger:** Customer received the wrong sticker design, size, or finish.

1. Ask for a photo of the item received.
2. Verify against the order details in Shopify.
3. If confirmed incorrect:
   - Apologize and ship the correct item immediately via Printful reprint.
   - Do not require the customer to return the wrong item (cost of return exceeds sticker value).
4. If the order details match what the customer received (customer ordered the wrong item):
   - Politely clarify. Offer a one-time courtesy replacement or a discount code for their next order. Use judgment based on order history.

**Response template:** `wrong-item-received`

---

## Workflow 4: Address Change

**Trigger:** Customer wants to change the shipping address after placing an order.

1. Check the fulfillment status in Printful:
   - **Not yet in production:** Update the address in Shopify and Printful. Confirm the change to the customer.
   - **In production or shipped:** Inform the customer the order cannot be redirected. Offer to send a second shipment to the new address at cost, or attempt a carrier intercept if the carrier supports it.
2. If the package is returned to sender due to a bad address:
   - Reship to the corrected address at no additional charge (first occurrence).
   - For repeat occurrences, charge reshipping cost.

**Response template:** `address-change-request`

---

## Workflow 5: Cancellation

**Trigger:** Customer wants to cancel an order.

1. Check the fulfillment status in Printful:
   - **Not yet in production:** Cancel the order in Printful, then cancel and refund in Shopify. Confirm to the customer.
   - **In production:** Attempt to cancel in Printful. If cancellation is accepted, refund in full. If Printful cannot cancel, inform the customer the order will ship and offer a return label or suggest they keep/gift the item.
   - **Shipped:** Cannot cancel. See Workflow 1 for tracking, or offer a courtesy discount on a future order.
2. Process the refund to the original payment method. Refund processing time is 5-10 business days depending on the bank.

**Response template:** `order-cancellation`

---

## Workflow 6: Size, Finish, and Material Questions

**Trigger:** Customer asks pre-sale questions about sticker specs.

1. Refer to the product listing details and the sticker buying guide (`docs/guides/sticker-buying-guide.md`).
2. Common answers:
   - **Sizes:** Measured by the longest dimension. Exact dimensions are listed on each product page.
   - **Finish:** Matte (no glare, smooth feel), glossy (shiny, vibrant colors), holographic (rainbow shimmer effect).
   - **Material:** Vinyl, waterproof, UV-resistant. Safe for outdoor use.
   - **Die-cut vs. kiss-cut:** Die-cut is cut to the sticker shape. Kiss-cut is on a rectangular backing for easy peeling.
3. If the customer needs a custom size or finish not listed, note the request and check feasibility with Printful before promising anything.

**Response template:** `product-info-response`

---

## Escalation Rules

Escalate to the store owner immediately for:

- Refund requests above $10.
- Legal threats or intellectual property complaints.
- Press or influencer inquiries.
- Bulk/wholesale pricing requests.
- Any situation not covered by these workflows.
- Repeat complaints from the same customer (3+ tickets).
- Social media callouts or public complaints.

### Escalation Process

1. Tag the ticket as "Escalated" in the support system.
2. Add a summary note: customer name, order number, issue, what has been done so far.
3. Notify the store owner via the designated channel (email or Slack).
4. Acknowledge to the customer that their issue has been escalated and provide a timeline (24-48 hours).

---

## Metrics to Track

| Metric | Target |
|--------|--------|
| First response time | Under 24 hours |
| Resolution time | Under 48 hours |
| Customer satisfaction (CSAT) | 90%+ |
| Replacement rate | Under 5% of orders |
| Escalation rate | Under 10% of tickets |

Review these monthly and adjust workflows if targets are consistently missed.
