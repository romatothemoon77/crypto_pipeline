# 🏗 System Architecture

## Data Flow
Binance API]
↓
[Python ETL Script]
↓
[Selectel S3] ←→ [ClickHouse]
↓
[Grafana]

## Components

### Data Collection Layer
- **Python ETL**: Collects real-time crypto prices from Binance API
- **Schedule**: Runs every 5 minutes via cron

### Storage Layer  
- **S3 (Bronze)**: Raw JSON data for data lake
- **ClickHouse (Silver)**: Processed data for analytics

### Visualization Layer
- **Grafana**: Real-time dashboards and monitoring

### Infrastructure
- **Docker**: Containerization
- **TimeWeb**: Cloud hosting

## Data Model
- **Raw Data**: Full Binance API response stored in S3
- **Processed Data**: Top 15 crypto pairs in ClickHouse
- **Update Frequency**: Every 5 minutes
