#!/bin/bash

echo "🚀 Starting full crypto-pipeline..."

# Определяем пути
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$SCRIPT_DIR"

echo "📁 Project root: $PROJECT_ROOT"

# Активируем виртуальное окружение
VENV_PATH="$PROJECT_ROOT/venv"
if [ -d "$VENV_PATH" ]; then
    echo "🐍 Activating Python virtual environment..."
    source "$VENV_PATH/bin/activate"
else
    echo "⚠️ Virtual environment not found at $VENV_PATH"
    echo "   You can create it using:"
    echo "   python3 -m venv venv && source venv/bin/activate && pip install kafka-python"
    exit 1
fi

# Проверяем наличие kafka-python
if ! python -c "import kafka" &>/dev/null; then
    echo "📦 Installing missing dependency: kafka-python..."
    pip install kafka-python
fi

# Запускаем Kafka
echo "📊 Starting Kafka..."
./kafka_scripts/start_kafka.sh

# Ждем запуска Kafka
echo "⏳ Waiting for Kafka to initialize..."
sleep 15

# Проверяем что Kafka работает
echo "🔍 Checking Kafka status..."
./kafka_scripts/status_kafka.sh

# Запускаем консьюмер в фоне
echo "📥 Starting crypto consumer..."
python scripts/crypto_consumer.py &
CONSUMER_PID=$!
echo "📝 Consumer PID: $CONSUMER_PID"

# Ждем немного перед запуском продюсера
sleep 5

# Запускаем продюсер
echo "📤 Starting Bybit producer..."
python scripts/bybit_producer.py
PRODUCER_PID=$!
echo "�� Producer PID: $PRODUCER_PID"

echo ""
echo "✅ All services started!"
echo "🐘 Kafka: running on ports 2181/9092"
echo "📥 Consumer: PID $CONSUMER_PID (background)"
echo "📤 Producer: PID $PRODUCER_PID"
echo ""
echo "🛑 To stop everything, press Ctrl+C"

