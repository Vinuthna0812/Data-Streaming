from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

events = ['click', 'view', 'purchase']

print('Kafka producer running...')

while True:
    data = {
        'user_id': random.randint(1, 100),
        'event': random.choice(events),
        'timestamp': time.time()
    }
    producer.send('user-events', value=data)
    producer.flush()
    print('Sent:', data)
    time.sleep(1)
