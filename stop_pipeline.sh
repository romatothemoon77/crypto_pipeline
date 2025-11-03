#!/bin/bash

echo "🛑 Stopping full crypto-pipeline..."

# Останавливаем продюсер и консьюмер
echo "📤 Stopping producer and consumer..."
pkill -f "python.*bybit_producer.py" || true
pkill -f "python.*crypto_consumer.py" || true
sleep 3

# Останавливаем Kafka
echo "📊 Stopping Kafka..."
./kafka_scripts/stop_kafka.sh

echo "✅ Crypto-pipeline stopped!"
