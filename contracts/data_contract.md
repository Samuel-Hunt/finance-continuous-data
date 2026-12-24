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

## SCHEMA Definition
|Field | Type | Description                             |
| event_id | STRING | UUID for trade event              |
| symbol | STRING | Stock ticker identifier             | 
| price | DOUBLE | generated stock price                | 
| volume | INTEGER | generated stock amount             | 
| timestamp | STRING | generated time of stock purchase |


## JSON payload
{
    "event_id": "evt_9876543210_abc",
    "symbol": "AAPL",
    "price": 175.50,
    "volume": 100,
    "timestamp": "2026-09-19T14:09:08Z"
}