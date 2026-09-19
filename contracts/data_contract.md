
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