# Data Contract: Trade Events Payload

This specification defines the JSON schema emitted by Sam Hunt (Producer) into the Kafka `stock-trades` topic and consumed downstream by John Adkins (PySpark Structured Streaming).

## Sample Payload

```json
{
  "event_id": "a1b2c3d4-5678-90ef-ghij-klmnopqrstuv",
  "ticker": "AAPL",
  "price": 182.45,
  "volume": 50,
  "timestamp": "2026-09-14T12:45:00Z"
}
