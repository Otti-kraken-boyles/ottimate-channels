# Ottimate Channels — Canonical Contracts

## ApprovalAction

All channel adapters (Slack, email, SMS, …) translate their native user interactions
into this single canonical payload before forwarding to Ottimate.

### Endpoint

```
POST /v1/approvals/action
Content-Type: application/json
Authorization: Bearer <service-token>
```

### Request body

```json
{
  "invoice_id": 12345678,
  "user_id": 98765,
  "action": "approve",
  "channel": "slack",
  "comment": "Looks good — matches the PO.",
  "metadata": {
    "slack_user_id": "U0123ABCDEF",
    "slack_message_ts": "1712345678.123456",
    "slack_channel_id": "C0456GHIJKL"
  }
}
```

### Field reference

| Field | Type | Required | Description |
|---|---|---|---|
| `invoice_id` | integer | yes | Ottimate invoice identifier |
| `user_id` | integer | yes | Ottimate user performing the action |
| `action` | enum | yes | One of `approve`, `reject`, `hold` |
| `channel` | enum | yes | Originating channel: `slack`, `email`, `sms`, `web` |
| `comment` | string | no | Optional free-text note attached to the action |
| `metadata` | object | no | Channel-specific context (pass-through, not interpreted by Ottimate) |

### Response — success (`200 OK`)

```json
{
  "invoice_id": 12345678,
  "action": "approve",
  "status": "accepted",
  "processed_at": "2026-04-16T20:00:00Z"
}
```

### Response — error (`4xx / 5xx`)

```json
{
  "detail": "Invoice 12345678 is not in a pending-approval state."
}
```

### Notes

- `action` values are **lowercase** strings. Channel adapters must normalise before
  forwarding (e.g. Slack button `value: "APPROVE"` → `"approve"`).
- `metadata` is opaque to Ottimate; store it for audit purposes only.
- Idempotency: submitting the same `(invoice_id, user_id, action)` within 60 s returns
  the original accepted response without re-processing.
