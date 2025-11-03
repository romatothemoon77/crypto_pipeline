# 🚀 Real-time Crypto Data Pipeline

End-to-end real-time pipeline for collecting cryptocurrency market data from multiple exchanges (Bybit, Binance, Coinbase, Kraken) and storing it in ClickHouse with optional backup to Selectel S3.

## 🧠 Overview

This project is a modular **real-time crypto data pipeline** built on top of:
- **Producers** — fetch market data from exchanges and push to **Kafka**
- **Consumers** — consume Kafka messages and write into **ClickHouse**
- **S3 Backup** — store data snapshots to **Selectel S3**
- **Config Management** — environment variables handled securely via `.env`

---

## 🛠 Tech Stack

| Component | Technology |
|------------|-------------|
| Data Sources | Bybit, Binance, Coinbase, Kraken APIs |
| Message Broker | **Apache Kafka** |
| Data Processing | **Python 3.12**, `kafka-python`, `clickhouse-driver` |
| Storage | **ClickHouse** |
| Cloud Backup | **Selectel S3** |
| Configuration | **dotenv (.env)** |
| Infrastructure | Local / Cloud VM (e.g., TimeWeb Cloud) |

---

## 🧩 Architecture

