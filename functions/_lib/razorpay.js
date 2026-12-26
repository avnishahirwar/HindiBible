export const SUPPORTER_PLANS = Object.freeze({
  "monthly-51": { label: "सहयोगी", amount: 5100, period: "monthly", display: "₹51 / माह" },
  "monthly-101": { label: "साथी", amount: 10100, period: "monthly", display: "₹101 / माह" },
  "monthly-251": { label: "संरक्षक", amount: 25100, period: "monthly", display: "₹251 / माह" },
  "monthly-501": { label: "विशेष संरक्षक", amount: 50100, period: "monthly", display: "₹501 / माह" },
  "yearly-501": { label: "वार्षिक सहयोगी", amount: 50100, period: "yearly", display: "₹501 / वर्ष" },
  "yearly-1001": { label: "वार्षिक साथी", amount: 100100, period: "yearly", display: "₹1,001 / वर्ष" },
  "yearly-2501": { label: "वार्षिक संरक्षक", amount: 250100, period: "yearly", display: "₹2,501 / वर्ष" },
  "yearly-5001": { label: "वार्षिक विशेष संरक्षक", amount: 500100, period: "yearly", display: "₹5,001 / वर्ष" }
});

const encoder = new TextEncoder();

export function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: {
      "content-type": "application/json; charset=utf-8",
      "cache-control": "no-store"
    }
  });
}

export function isSameOrigin(request) {
  const origin = request.headers.get("Origin");
  if (!origin) return false;
  try {
    return new URL(origin).origin === new URL(request.url).origin;
  } catch {
    return false;
  }
}

export async function readJson(request, maxBytes = 4096) {
  const contentType = request.headers.get("content-type") || "";
  if (!contentType.toLowerCase().includes("application/json")) {
    throw new Error("JSON request required");
  }
  const raw = await request.text();
  if (encoder.encode(raw).length > maxBytes) throw new Error("Request too large");
  return JSON.parse(raw);
}

export async function razorpayRequest(env, path, body) {
  if (!env.RAZORPAY_KEY_ID || !env.RAZORPAY_KEY_SECRET) {
    throw new Error("Payment gateway is not configured");
  }
  const auth = btoa(env.RAZORPAY_KEY_ID + ":" + env.RAZORPAY_KEY_SECRET);
  const response = await fetch("https://api.razorpay.com/v1" + path, {
    method: "POST",
    headers: {
      authorization: "Basic " + auth,
      "content-type": "application/json"
    },
    body: JSON.stringify(body)
  });
  const result = await response.json().catch(() => ({}));
  if (!response.ok) {
    // Do not expose gateway response details or credentials to public clients.
    throw new Error("Payment provider request failed");
  }
  return result;
}

export async function sha256Hex(value) {
  const digest = await crypto.subtle.digest("SHA-256", encoder.encode(value));
  return Array.from(new Uint8Array(digest), byte => byte.toString(16).padStart(2, "0")).join("");
}

export function randomToken() {
  const bytes = crypto.getRandomValues(new Uint8Array(32));
  return Array.from(bytes, byte => byte.toString(16).padStart(2, "0")).join("");
}

export async function verifyRazorpayWebhook(rawBody, signature, secret) {
  if (!signature || !secret) return false;
  const key = await crypto.subtle.importKey(
    "raw",
    encoder.encode(secret),
    { name: "HMAC", hash: "SHA-256" },
    false,
    ["sign"]
  );
  const mac = await crypto.subtle.sign("HMAC", key, encoder.encode(rawBody));
  const expected = Array.from(new Uint8Array(mac), byte => byte.toString(16).padStart(2, "0")).join("");
  const received = signature.toLowerCase();
  if (expected.length !== received.length) return false;
  let mismatch = 0;
  for (let i = 0; i < expected.length; i += 1) {
    mismatch |= expected.charCodeAt(i) ^ received.charCodeAt(i);
  }
  return mismatch === 0;
}
