import {
  json,
  isSameOrigin,
  readJson,
  razorpayRequest,
  sha256Hex
} from "../../_lib/razorpay.js";

export async function onRequestPost({ request, env }) {
  if (!isSameOrigin(request)) return json({ error: "अनुरोध सत्यापित नहीं हो सका।" }, 403);
  if (!env.SUPPORTERS_DB || !env.RAZORPAY_KEY_ID || !env.RAZORPAY_KEY_SECRET) {
    return json({ error: "सदस्यता प्रबंधन अभी उपलब्ध नहीं है।" }, 503);
  }

  let body;
  try {
    body = await readJson(request);
  } catch {
    return json({ error: "कृपया वैध अनुरोध भेजें।" }, 400);
  }

  const subscriptionId = String(body.subscriptionId || "");
  const cancelToken = String(body.cancelToken || "");
  if (!/^sub_[A-Za-z0-9]+$/.test(subscriptionId) || !/^[a-f0-9]{64}$/.test(cancelToken)) {
    return json({ error: "सदस्यता विवरण मान्य नहीं हैं।" }, 400);
  }

  try {
    const record = await env.SUPPORTERS_DB.prepare(
      "SELECT cancel_token_hash, status FROM supporter_subscriptions WHERE razorpay_subscription_id = ?"
    ).bind(subscriptionId).first();

    if (!record) return json({ error: "सदस्यता नहीं मिली।" }, 404);
    const providedHash = await sha256Hex(cancelToken);
    if (providedHash !== record.cancel_token_hash) {
      return json({ error: "सदस्यता प्रबंधन की पुष्टि नहीं हो सकी।" }, 403);
    }

    const cancelled = await razorpayRequest(
      env,
      "/subscriptions/" + encodeURIComponent(subscriptionId) + "/cancel",
      { cancel_at_cycle_end: true }
    );

    await env.SUPPORTERS_DB.prepare(
      "UPDATE supporter_subscriptions SET status = ?, current_end = ?, updated_at = ? WHERE razorpay_subscription_id = ?"
    ).bind(
      cancelled.status === "cancelled" ? "cancelled" : "cancel_scheduled",
      cancelled.current_end || null,
      new Date().toISOString(),
      subscriptionId
    ).run();

    return json({
      ok: true,
      status: cancelled.status === "cancelled" ? "cancelled" : "cancel_scheduled",
      message: "रद्द करने का अनुरोध दर्ज हुआ है। मौजूदा भुगतान अवधि के अंत में सदस्यता बंद होगी।"
    });
  } catch {
    return json({ error: "सदस्यता रद्द करने का अनुरोध पूरा नहीं हो सका।" }, 502);
  }
}
