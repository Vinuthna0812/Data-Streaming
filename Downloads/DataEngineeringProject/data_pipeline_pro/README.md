# Data Pipeline Pro

## Overview
A full-stack real-time data pipeline project using Flask, Kafka, Spark, and a simple analytics dashboard.

## Project Structure
```
data_pipeline_pro/
│
├── api/
│   └── app.py
├── kafka/
│   ├── producer.py
│   └── consumer.py
├── spark/
│   └── spark_job.py
├── storage/
│   └── output.csv
├── analytics/
│   └── dashboard.py
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Components

### 1. Flask API (Ingestion)
Receives JSON event data on `/ingest`, adds a timestamp, and sends it to Kafka.

### 2. Kafka Consumer
Reads from the `user-events` topic, filters purchase events, and appends all events to `storage/output.csv`.

### 3. Spark Processing
Loads the CSV data and performs event counts using Spark.

### 4. Analytics Dashboard
Reads `storage/output.csv`, aggregates event types, and displays a bar chart.

### 5. Docker Compose
Starts Zookeeper and Kafka for local testing.

## How to Run

1. Start Docker services:

```bash
docker-compose up -d
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the Flask API:

```bash
python api/app.py
```

4. Start the Kafka consumer in another terminal:

```bash
python kafka/consumer.py
```

5. Send events to the API:

```bash
curl -X POST http://localhost:5000/ingest -H "Content-Type: application/json" -d '{"user_id": 1, "event": "click"}'
```

6. Run analytics:

```bash
python spark/spark_job.py
python analytics/dashboard.py
```
