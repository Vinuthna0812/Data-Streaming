from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'user-events',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

print("Consumer running...")

for msg in consumer:
    data = msg.value

    if data["event"] == "purchase":
        print("💰 Purchase:", data)

    with open("storage/output.csv", "a") as f:
        f.write(f"{data['user_id']},{data['event']},{data['timestamp']}\n")
