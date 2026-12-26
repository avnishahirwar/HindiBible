CREATE TABLE IF NOT EXISTS supporter_plans (
  plan_key TEXT PRIMARY KEY,
  razorpay_plan_id TEXT NOT NULL UNIQUE,
  amount_paise INTEGER NOT NULL,
  billing_period TEXT NOT NULL CHECK (billing_period IN ('monthly', 'yearly')),
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS supporter_subscriptions (
  razorpay_subscription_id TEXT PRIMARY KEY,
  plan_key TEXT NOT NULL,
  amount_paise INTEGER NOT NULL,
  billing_period TEXT NOT NULL CHECK (billing_period IN ('monthly', 'yearly')),
  status TEXT NOT NULL,
  cancel_token_hash TEXT NOT NULL,
  current_end INTEGER,
  last_payment_id TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_supporter_subscriptions_status
  ON supporter_subscriptions(status);

CREATE TABLE IF NOT EXISTS razorpay_webhook_events (
  event_id TEXT PRIMARY KEY,
  event_type TEXT NOT NULL,
  processed_at TEXT NOT NULL
);
