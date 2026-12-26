# Hindi Bible — Razorpay recurring supporter subscriptions

## Current implementation

The site includes an optional recurring supporter membership in the existing About page. The Bible text, chapters, search and standard reading features remain free. A subscription is voluntary support for site maintenance and original study features; it does not unlock or restrict scripture.

The current proposed amounts in the preview UI are:

| Period | Options |
|---|---|
| Monthly | ₹51, ₹101, ₹251, ₹501 |
| Yearly | ₹501, ₹1,001, ₹2,501, ₹5,001 |

These amounts are proposals and must be confirmed by the site owner before Live Mode. The API creates a Razorpay plan for the selected fixed plan key when it is first used, then stores the resulting plan ID in D1. The browser cannot set an arbitrary amount or send a Razorpay plan ID.

Each subscription is created with a maximum of 120 billing cycles. That is 10 years for a monthly plan and 120 years for a yearly plan. Confirm the cycle cap before production activation.

## Endpoints and data

- POST /api/subscriptions/create — validates the fixed plan key, creates or reuses the corresponding Razorpay plan, creates a hosted subscription checkout and stores a random cancellation token hash.
- POST /api/subscriptions/cancel — validates the cancellation token and requests cancellation at the end of the current billing cycle.
- POST /api/webhooks/razorpay — verifies the exact raw webhook body using HMAC-SHA256 before processing a Razorpay subscription event.

Cloudflare D1 binding: SUPPORTERS_DB.

Migration files:
- migrations/0001_supporter_subscriptions.sql
- migrations/0002_webhook_ordering.sql

The database stores plan IDs, Razorpay subscription IDs, fixed plan amounts, status, current billing end, the last payment ID, a hash of the customer cancellation token, and webhook event IDs. It does not store card numbers, UPI IDs, UPI PINs, OTPs, bank passwords, customer phone numbers or customer email addresses.

Webhook event IDs are stored uniquely. The last provider event timestamp prevents a delayed older event from overwriting a newer subscription state.

## Razorpay and Cloudflare configuration

No Razorpay API keys or webhook secret are currently configured, so the hosted checkout and cancellation API return a not-configured response and no live payment can be collected.

For initial testing:

1. Use Razorpay Test Mode and create/configure a test merchant account.
2. In the Cloudflare Pages project hindi-bible, add encrypted Preview secrets:
   - RAZORPAY_KEY_ID
   - RAZORPAY_KEY_SECRET
   - RAZORPAY_WEBHOOK_SECRET
3. Keep Live Mode values out of Preview. Never put API keys or webhook secrets in GitHub, frontend JavaScript, Notion, or chat.
4. Register a Test Mode webhook at the current Preview hostname plus /api/webhooks/razorpay.
5. Subscribe to:
   - subscription.authenticated
   - subscription.activated
   - subscription.charged
   - subscription.completed
   - subscription.updated
   - subscription.pending
   - subscription.halted
   - subscription.cancelled
   - subscription.paused
   - subscription.resumed

The cancellation control is available in the same browser/device that started the subscription because its random cancellation token is held in local browser storage. If that storage is lost, the customer can revoke the mandate through their bank/UPI app where supported or request assistance through the site contact page.

## Production release conditions

- The current Cloudflare configuration binds the same SUPPORTERS_DB database to Preview and Production. Before Live Mode, create a separate production D1 database and switch the Production binding so test and live subscription records are isolated.
- Confirm the eight displayed amounts and 120-cycle limit with the site owner.
- Complete merchant KYC and confirm Subscriptions and the chosen recurring payment methods are enabled.
- Run test checkout, successful and failed payments, duplicate and out-of-order webhook delivery, and cancellation-at-cycle-end.
- Configure Production with Live Mode API keys, webhook secret and the dedicated production D1 database only after explicit owner approval.
- Verify the live customer flow and cancellation procedure before announcing the subscription option.

The website makes no 80G, charitable-registration or tax-deduction claim. Gateway and recurring-product fees depend on Razorpay merchant terms and payment method; confirm the applicable fees in the merchant account before launch.


## Build and release invariants

The Pages build retains the existing site contract: 1,394 HTML documents and 1,393 sitemap URLs. The subscription section is added to the existing About page and does not create another indexable page. The current preview build command checks these exact counts. A successful preview build is not a production release and does not enable payment collection.
