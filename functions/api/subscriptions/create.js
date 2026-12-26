import {
  SUPPORTER_PLANS,
  json,
  isSameOrigin,
  readJson,
  razorpayRequest,
  randomToken,
  sha256Hex
} from "../../_lib/razorpay.js";

export async function onRequestPost({ request, env }) {
  if (!isSameOrigin(request)) return json({ error: "अनुरोध सत्यापित नहीं हो सका।" }, 403);
  if (!env.SUPPORTERS_DB || !env.RAZORPAY_KEY_ID || !env.RAZORPAY_KEY_SECRET) {
    return json({ error: "सदस्यता भुगतान अभी सेटअप नहीं हुआ है।" }, 503);
  }

  let body;
  try {
    body = await readJson(request);
  } catch {
    return json({ error: "कृपया वैध अनुरोध भेजें।" }, 400);
  }

  const plan = SUPPORTER_PLANS[body.planKey];
  if (!plan) return json({ error: "कृपया उपलब्ध सदस्यता योजना चुनें।" }, 400);

  try {
    let savedPlan = await env.SUPPORTERS_DB
      .prepare("SELECT razorpay_plan_id FROM supporter_plans WHERE plan_key = ?")
      .bind(body.planKey)
      .first();

    if (!savedPlan) {
      const createdPlan = await razorpayRequest(env, "/plans", {
        period: plan.period,
        interval: 1,
        item: {
          name: "Hindi Bible Website Support — " + plan.label,
          amount: plan.amount,
          currency: "INR",
          description: "वैकल्पिक वेबसाइट रखरखाव सहयोग; बाइबिल पठन मुफ्त रहता है।"
        },
        notes: { source: "hindi-bible.pages.dev", plan_key: body.planKey }
      });
      await env.SUPPORTERS_DB.prepare(
        "INSERT OR IGNORE INTO supporter_plans (plan_key, razorpay_plan_id, amount_paise, billing_period, created_at) VALUES (?, ?, ?, ?, ?)"
      ).bind(body.planKey, createdPlan.id, plan.amount, plan.period, new Date().toISOString()).run();
      savedPlan = await env.SUPPORTERS_DB
        .prepare("SELECT razorpay_plan_id FROM supporter_plans WHERE plan_key = ?")
        .bind(body.planKey)
        .first();
    }

    if (!savedPlan?.razorpay_plan_id) {
      return json({ error: "सदस्यता योजना तैयार नहीं हो सकी।" }, 502);
    }

    const subscription = await razorpayRequest(env, "/subscriptions", {
      plan_id: savedPlan.razorpay_plan_id,
      total_count: plan.period === "monthly" ? 120 : 10,
      quantity: 1,
      customer_notify: true,
      notes: {
        source: "hindi-bible.pages.dev",
        plan_key: body.planKey,
        consent: "voluntary-recurring-support"
      }
    });

    if (!subscription.id || !subscription.short_url) {
      return json({ error: "भुगतान लिंक तैयार नहीं हो सका।" }, 502);
    }

    const cancelToken = randomToken();
    const cancelTokenHash = await sha256Hex(cancelToken);
    const now = new Date().toISOString();

    await env.SUPPORTERS_DB.prepare(
      "INSERT INTO supporter_subscriptions (razorpay_subscription_id, plan_key, amount_paise, billing_period, status, cancel_token_hash, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)"
    ).bind(
      subscription.id,
      body.planKey,
      plan.amount,
      plan.period,
      subscription.status || "created",
      cancelTokenHash,
      now,
      now
    ).run();

    return json({
      checkoutUrl: subscription.short_url,
      subscriptionId: subscription.id,
      cancelToken,
      plan: { label: plan.label, display: plan.display, period: plan.period }
    });
  } catch (error) {
    const notConfigured = error?.message === "Payment gateway is not configured";
    return json({
      error: notConfigured ? "पेमेंट गेटवे की सर्वर सेटिंग अभी पूरी नहीं है।" : "सदस्यता लिंक बनाते समय त्रुटि हुई। कृपया बाद में पुनः प्रयास करें।"
    }, notConfigured ? 503 : 502);
  }
}
