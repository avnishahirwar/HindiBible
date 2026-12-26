-- Store the timestamp of the most recent provider event. Older webhook deliveries
-- must not overwrite a newer subscription state.
ALTER TABLE supporter_subscriptions
  ADD COLUMN last_event_at INTEGER NOT NULL DEFAULT 0;
