# rtno-contracts

Shared telemetry contracts for the Real-Time Network Observability Engine.

This repository owns event schemas, compatibility rules, and contract fixtures used by the simulator, collector, analytics, and dashboards.

## Current contracts

| Version | Event | Schema |
|---|---|---|
| v1 | Packet window event | [`schemas/v1/packet-window-event.schema.json`](schemas/v1/packet-window-event.schema.json) |

A packet window event is an aggregated telemetry record for one router interface over a fixed time window. It is not one row per packet.

## Fixtures

Example valid and invalid events live under [`fixtures/v1/packet-window-event/`](fixtures/v1/packet-window-event/README.md).

| Type | Files |
|---|---|
| Valid | `normal-tcp-traffic.json`, `elevated-drop-udp-traffic.json` |
| Invalid | `missing-router-id.json`, `unknown-field.json`, `invalid-protocol.json`, `negative-packet-count.json` |

Validate fixtures locally:

```bash
pip install jsonschema
python3 scripts/validate_fixtures.py
```

Use these fixtures in simulator output tests, collector validation tests, and manual schema checks.

## Field reference (v1)

| Field | Type | Description |
|---|---|---|
| `event_time` | string (date-time) | UTC timestamp for the end of the aggregation window |
| `router_id` | string | Stable router identifier |
| `interface_id` | string | Interface name on the router |
| `region` | string | Region or site label |
| `packet_count` | integer (>= 0) | Packets observed in the window |
| `drop_count` | integer (>= 0) | Packets dropped in the window |
| `latency_ms_p50` | number (>= 0) | Median latency in milliseconds |
| `latency_ms_p95` | number (>= 0) | 95th percentile latency in milliseconds |
| `jitter_ms` | number (>= 0) | Latency variation in milliseconds |
| `protocol` | enum | `tcp`, `udp`, `icmp`, or `other` |
| `source` | string | Telemetry origin, such as `simulator` or `netflow` |

Cross-field rules documented outside JSON Schema:

- `drop_count` must be less than or equal to `packet_count`
- `latency_ms_p95` should be greater than or equal to `latency_ms_p50`

## How other repos should consume this contract

### rtno-simulator

- Generate events that validate against `schemas/v1/packet-window-event.schema.json`
- Use stable `router_id`, `interface_id`, and `region` values
- Set `source` to `simulator`

### rtno-collector

- Validate every incoming event against the schema before batching
- Reject unknown fields because `additionalProperties` is `false`
- Map validated fields directly to ClickHouse columns with the same names

### rtno-platform

- Create ClickHouse tables whose column names and types align with this schema
- Treat this repository as the source of truth when writing migrations

### rtno-analytics and rtno-dashboards

- Query the same field names defined here
- Do not introduce alternate names such as `latency_p95` or `drops`

## Validation example

Using Python with `jsonschema`:

```bash
pip install jsonschema
```

```python
import json
from jsonschema import Draft202012Validator

schema = json.load(open("schemas/v1/packet-window-event.schema.json"))
event = json.load(open("event.json"))

Draft202012Validator(schema).validate(event)
```

Go services can use libraries such as `github.com/santhosh-tekuri/jsonschema` against the same schema file.

## Change policy

If a field is added, renamed, or removed, update this repository first. Other repos should depend on a released schema version rather than inventing local event formats.
