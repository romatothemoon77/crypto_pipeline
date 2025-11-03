Вот готовый полноценный файл `setup.md`, который можно **просто скопировать и вставить** в корень проекта 👇

---

````markdown
# ⚙️ Setup Instructions

## Prerequisites
Перед запуском убедись, что установлены:
- **Python 3.9+**
- **Docker & Docker Compose**
- **Selectel S3** (создан бакет и доступ через Access/Secret ключи)
- **ClickHouse** (локально или в облаке)
- **Kafka** (запускается через скрипт `start_kafka.sh`)

---

## 🚀 Quick Start

### Клонируй репозиторий
```bash
git clone https://github.com/romatothemoon77/crypto_pipeline.git
cd crypto_pipeline
````

---

### Настрой окружение

Создай `.env` на основе примера:

```bash
cp .env.example .env
```

Заполни данные доступа:

```bash
# Selectel S3
S3_ENDPOINT=https://s3.ru-7.storage.selcloud.ru
S3_REGION=ru-7
S3_ACCESS_KEY=<your-access-key>
S3_SECRET_KEY=<your-secret-key>
S3_BUCKET=crypto-data-yourname

# ClickHouse
CLICKHOUSE_HOST=localhost
CLICKHOUSE_PORT=9000
CLICKHOUSE_USER=default
CLICKHOUSE_PASSWORD=

# Kafka
KAFKA_BOOTSTRAP_SERVERS=localhost:9092
KAFKA_TOPIC=crypto-prices
KAFKA_GROUP_ID=crypto-consumer-group
```

---

### Установи зависимости Python

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

### Запусти инфраструктуру

Kafka, Zookeeper и ClickHouse можно поднять автоматически:

```bash
./kafka_scripts/start_kafka.sh
```

Проверить, что Kafka работает:

```bash
./kafka_scripts/status_kafka.sh
```

---

###  Запусти весь пайплайн 🚀

Один скрипт — и всё работает:

```bash
./start_pipeline.sh
```

Этот скрипт:

* Запускает Kafka (если не запущена);
* Поднимает Python-консьюмера (слушает `crypto-prices`);
* Запускает продюсера (отправляет реальные данные с бирж).

---

### Останови пайплайн 🛑

```bash
./stop_pipeline.sh
```

Он корректно завершает продюсера, консьюмера и Kafka-сервисы.

---

## Testing Configuration

Проверить, что `.env` корректно читается:

```bash
python scripts/test_config.py
```

Если видишь  `S3`, `ClickHouse` и `Kafka` параметры — всё настроено правильно.

---

## Result

После запуска пайплайна:

* Реальные криптокотировки стримятся через **Kafka**
* Сырые данные попадают в **Selectel S3 (Bronze)**
* Очистка и аналитика — в **ClickHouse (Silver)**

