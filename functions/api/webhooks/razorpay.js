import { json, verifyRazorpayWebhook } from "../../_lib/razorpay.js";

const SUPPORTED_EVENTS = new Set([
  "subscription.authenticated",
  "subscription.activated",
  "subscription.charged",
  "subscription.completed",
  "subscription.updated",
  "subscription.pending",
  "subscription.halted",
  "subscription.cancelled",
  "subscription.paused",
  "subscription.resumed"
]);

export async function onRequestPost({ request, env }) {
  if (!env.SUPPORTERS_DB || !env.RAZORPAY_WEBHOOK_SECRET) {
    return json({ error: "Webhook receiver is not configured" }, 503);
  }

  const rawBody = await request.text();
  if (rawBody.length > 262144) return json({ error: "Payload too large" }, 413);

  const signature = request.headers.get("X-Razorpay-Signature");
  const eventId = request.headers.get("x-razorpay-event-id");
  if (!(await verifyRazorpayWebhook(rawBody, signature, env.RAZORPAY_WEBHOOK_SECRET))) {
    return json({ error: "Invalid webhook signature" }, 401);
  }

  let event;
  try {
    event = JSON.parse(rawBody);
  } catch {
    return json({ error: "Invalid webhook body" }, 400);
  }

  if (!SUPPORTED_EVENTS.has(event?.event)) return json({ received: true, ignored: true });
  const subscription = event?.payload?.subscription?.entity;
  if (!subscription?.id || !eventId) {
    return json({ error: "Required webhook fields are missing" }, 400);
  }

  const statusByEvent = {
    "subscription.authenticated": "authenticated",
    "subscription.activated": "active",
    "subscription.charged": "active",
    "subscription.completed": "completed",
    "subscription.pending": "pending",
    "subscription.halted": "halted",
    "subscription.cancelled": "cancelled",
    "subscription.paused": "paused",
    "subscription.resumed": "active"
  };
  const status = event.event === "subscription.updated"
    ? String(subscription.status || "unknown")
    : statusByEvent[event.event];

  const eventTime = Number(event.created_at);
  if (!Number.isSafeInteger(eventTime) || eventTime < 0) {
    return json({ error: "Invalid event timestamp" }, 400);
  }

  try {
    const eventInsert = env.SUPPORTERS_DB.prepare(
      "INSERT OR IGNORE INTO razorpay_webhook_events (event_id, event_type, processed_at) VALUES (?, ?, ?)"
    ).bind(eventId, event.event, new Date().toISOString());

    const paymentId = event?.payload?.payment?.entity?.id || null;
    const subscriptionUpdate = env.SUPPORTERS_DB.prepare(
      "UPDATE supporter_subscriptions SET status = ?, " +
      "current_end = COALESCE(?, current_end), " +
      "last_payment_id = COALESCE(?, last_payment_id), " +
      "last_event_at = ?, updated_at = ? " +
      "WHERE razorpay_subscription_id = ? AND last_event_at <= ?"
    ).bind(
      status,
      Number.isInteger(subscription.current_end) ? subscription.current_end : null,
      paymentId,
      eventTime,
      new Date().toISOString(),
      subscription.id,
      eventTime
    );

    // D1 batch is transactional. The event ID is unique and event time ordering
    // prevents delayed older events from reverting a newer subscription status.
    await env.SUPPORTERS_DB.batch([eventInsert, subscriptionUpdate]);
    return json({ received: true });
  } catch {
    return json({ error: "Webhook could not be processed; provider may retry" }, 500);
  }
}
