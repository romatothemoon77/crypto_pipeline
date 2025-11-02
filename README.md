#🚀 Real-time Crypto Data Pipeline

## 📊 Overview
End-to-end data pipeline collecting real-time cryptocurrency prices from Binance API, storing in ClickHouse, and visualizing in Grafana.

## 🛠 Tech Stack
- **Data Collection**: Python, Requests, Schedule
- **Storage**: ClickHouse, Selectel S3
- **Orchestration**: Docker, Docker Compose  
- **Visualization**: Grafana
- **Infrastructure**: TimeWeb Cloud

## 🏗 Architecture
[Binance API] → [Python ETL] → [Selectel S3] + [ClickHouse] → [Grafana]
## 🚀 Quick Start
```bash
docker-compose up -d
pip install -r requirements.txt
python scripts/crypto_pipeline.py## 🚀 Quick Start

