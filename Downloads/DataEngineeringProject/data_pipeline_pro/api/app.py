from flask import Flask, request, jsonify
from kafka import KafkaProducer
import json
import time

app = Flask(__name__)

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

@app.route('/ingest', methods=['POST'])
def ingest():
    data = request.json
    data['timestamp'] = time.time()

    producer.send('user-events', value=data)

    return jsonify({"status": "sent to kafka"}), 200

if __name__ == '__main__':
    app.run(debug=True)
