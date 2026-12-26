import { json, verifyRazorpayWebhook } from "../../_lib/razorpay.js";

export async function onRequestPost({ request, env }) {
  if (!env.SUPPORTERS_DB || !env.RAZORPAY_WEBHOOK_SECRET) {
    return json({ error: "Webhook receiver is not configured" }, 503);
  }

  const rawBody = await request.text();
  const signature = request.headers.get("X-Razorpay-Signature");
  const eventId = request.headers.get("x-razorpay-event-id");
  const valid = await verifyRazorpayWebhook(rawBody, signature, env.RAZORPAY_WEBHOOK_SECRET);
  if (!valid) return json({ error: "Invalid webhook signature" }, 401);

  let event;
  try {
    event = JSON.parse(rawBody);
  } catch {
    return json({ error: "Invalid webhook body" }, 400);
  }

  const subscription = event?.payload?.subscription?.entity;
  if (!subscription?.id || !event?.event || !eventId) {
    return json({ error: "Required webhook fields are missing" }, 400);
  }

  try {
    const paymentId = event?.payload?.payment?.entity?.id || null;
    const result = await env.SUPPORTERS_DB.prepare(
      "UPDATE supporter_subscriptions SET status = ?, current_end = COALESCE(?, current_end), last_payment_id = COALESCE(?, last_payment_id), updated_at = ? WHERE razorpay_subscription_id = ?"
    ).bind(
      String(subscription.status || event.event),
      Number.isInteger(subscription.current_end) ? subscription.current_end : null,
      paymentId,
      new Date().toISOString(),
      subscription.id
    ).run();

    // Unknown subscriptions are retried by the provider rather than silently marked processed.
    if (!result.meta || result.meta.changes < 1) {
      return json({ error: "Subscription record not found yet" }, 500);
    }

    await env.SUPPORTERS_DB.prepare(
      "INSERT OR IGNORE INTO razorpay_webhook_events (event_id, event_type, processed_at) VALUES (?, ?, ?)"
    ).bind(eventId, event.event, new Date().toISOString()).run();

    return json({ received: true });
  } catch {
    return json({ error: "Webhook could not be processed" }, 500);
  }
}
