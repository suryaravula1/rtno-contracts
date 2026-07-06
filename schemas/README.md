# Schemas

Versioned JSON Schema definitions for RTNO telemetry events.

## v1

| Schema | File | Purpose |
|---|---|---|
| Packet window event | [`v1/packet-window-event.schema.json`](v1/packet-window-event.schema.json) | Aggregated router/interface telemetry for a fixed time window |

Each schema file is the source of truth for event shape. Downstream repos should validate against these files rather than copying field lists into code comments.

Example events are in [`fixtures/v1/packet-window-event/`](../fixtures/v1/packet-window-event/README.md).
