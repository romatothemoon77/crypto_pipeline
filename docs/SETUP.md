# 🚀 Setup Instructions

## Prerequisites
- Docker & Docker Compose
- Python 3.9+
- Selectel S3 account

## Quick Start

1. **Clone repository**
   ```bash
   git clone https://github.com/yourusername/crypto-data-pipeline.git
   cd crypto-data-pipeline
2.Start infrastructure
docker-compose up -d
3.Configure environment
cp config/.env.example config/.env
4.Install Python dependencies
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
5.Run pipeline
python scripts/crypto_pipeline.py

