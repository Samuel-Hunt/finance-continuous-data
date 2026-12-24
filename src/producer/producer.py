# generate data for continuous finance data
from datetime import datetime, timezone
import time
import faker
import random

import os
from dotenv import load_dotenv
import json
from kafka import KafkaProducer

load_dotenv()
fake = faker.Faker()

KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVER")
KAFKA_TOPIC = os.getenv("KAFKA_TOPIC_NAME")

producer = KafkaProducer(
    bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
    key_serializer=lambda k: k.encode('utf-8'), 
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

TICKERS =  ['AAPL', 'GOOGL', 'MSFT', 'AMZN', 'TSLA',  'NVDA']
try: 
    while True:
        generated_payload = {
            "event_id": fake.uuid4(),
            "ticker": fake.random_element(elements=TICKERS),
            "price": round(random.uniform(100, 2000), 2),
            "volume": random.randint(100, 1000000),
            "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        producer.send(
            topic=KAFKA_TOPIC,
            key=generated_payload["ticker"],
            value=generated_payload,
        )
        time.sleep(0.1)  # Sleep for 0.1 seconds before generating the next payload
except KeyboardInterrupt:
    print("Data generation stopped.")
finally:
    producer.flush()