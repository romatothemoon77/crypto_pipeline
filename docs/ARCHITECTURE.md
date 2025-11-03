# System Architecture

## Data Flow
[Exchanges: Bybit, Binance, Coinbase, Kraken]
↓
[Kafka Producers]
↓
[Kafka Broker]
↓
[Kafka Consumer → ClickHouse + S3 Backup]

---

## Components

### Data Ingestion Layer
- **Kafka Producers (Python)** — собирают рыночные данные в реальном времени с нескольких криптобирж (Bybit, Binance, Coinbase, Kraken).  
  Каждый продюсер публикует JSON-сообщения в Kafka topic `crypto-prices`.
- **Kafka Broker** — обеспечивает буферизацию, доставку и масштабирование потока данных между продюсерами и консьюмерами.

---

### Processing & Storage Layer
- **Kafka Consumer (Python)** — подписан на topic `crypto-prices`, обрабатывает входящие сообщения и записывает их в:
  - **ClickHouse (Silver Layer)** — основное хранилище для аналитики и агрегаций;
  - **Selectel S3 (Bronze Layer)** — резервное хранилище для сырых JSON-дампов.
- **ClickHouse Schema** — оптимизирована под time-series данные:
  ```sql
  CREATE TABLE crypto_data.prices (
      symbol String,
      price Float64,
      source String,
      exchange String,
      asset_type String,
      volume Float64,
      timestamp DateTime
  ) ENGINE = MergeTree()
  ORDER BY (symbol, timestamp);
