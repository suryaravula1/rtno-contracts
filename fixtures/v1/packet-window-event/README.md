# Packet window event fixtures (v1)

Example events for [`schemas/v1/packet-window-event.schema.json`](../../../schemas/v1/packet-window-event.schema.json).

Use these files in simulator tests, collector validation tests, and local manual checks.

## Valid fixtures

| File | Scenario |
|---|---|
| [`valid/normal-tcp-traffic.json`](valid/normal-tcp-traffic.json) | Healthy TCP traffic with low drops and latency |
| [`valid/elevated-drop-udp-traffic.json`](valid/elevated-drop-udp-traffic.json) | UDP traffic with elevated drop rate and latency |

## Invalid fixtures

| File | Expected validation failure |
|---|---|
| [`invalid/missing-router-id.json`](invalid/missing-router-id.json) | Missing required field `router_id` |
| [`invalid/unknown-field.json`](invalid/unknown-field.json) | Unknown field `hostname` (`additionalProperties: false`) |
| [`invalid/invalid-protocol.json`](invalid/invalid-protocol.json) | `protocol` value `sctp` is not in the enum |
| [`invalid/negative-packet-count.json`](invalid/negative-packet-count.json) | `packet_count` is below minimum of 0 |

## Validate locally

```bash
pip install jsonschema
python3 scripts/validate_fixtures.py
```

The script checks that every valid fixture passes and every invalid fixture fails schema validation.
