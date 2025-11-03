import os
import json
import boto3
import requests
from datetime import datetime, timezone
from clickhouse_driver import Client
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config

print("🚀 Starting Crypto Pipeline...")

class CryptoDataPipeline:
    def __init__(self):
        # S3 клиент для Selectel
        self.s3 = boto3.client(
            's3',
            endpoint_url=Config.S3_ENDPOINT,
            region_name=Config.S3_REGION,
            aws_access_key_id=Config.S3_ACCESS_KEY,
            aws_secret_access_key=Config.S3_SECRET_KEY
        )
        self.bucket = "crypto-data-yourname"
        
        # ClickHouse клиент - используем localhost
        self.ch_client = Client(
            host='localhost',
            port=9000,
            user='default'
        )
        print("✅ Clients initialized")
    
    def get_crypto_prices(self):
        """Получаем актуальные цены с Binance API"""
        try:
            url = "https://api.binance.com/api/v3/ticker/price"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"❌ Ошибка получения данных: {e}")
            return []
    
    def save_to_s3(self, data):
        """Сохраняем сырые данные в S3"""
        try:
            timestamp = datetime.now(timezone.utc).strftime("%Y/%m/%d/%H-%M-%S")
            key = f"bronze/raw_prices/{timestamp}.json"
            
            s3_data = {
                'timestamp': datetime.now(timezone.utc).isoformat(),
                'data': data[:10],  # только первые 10 для теста
                'records_count': len(data),
                'source': 'binance_api'
            }
            
            self.s3.put_object(
                Bucket=self.bucket,
                Key=key,
                Body=json.dumps(s3_data, ensure_ascii=False, indent=2),
                ContentType='application/json'
            )
            print(f"✅ Данные сохранены в S3: {key}")
            return True
        except Exception as e:
            print(f"❌ Ошибка сохранения в S3: {e}")
            return False
    
    def save_to_clickhouse(self, data):
        """Сохраняем данные в ClickHouse"""
        try:
            # Берем только основные пары
            major_pairs = ['BTCUSDT', 'ETHUSDT', 'BNBUSDT', 'ADAUSDT']
            
            records = []
            for item in data:
                if item['symbol'] in major_pairs:
                    try:
                        records.append((item['symbol'], float(item['price'])))
                    except (ValueError, KeyError):
                        continue
            
            if records:
                self.ch_client.execute(
                    'INSERT INTO crypto_data.prices (symbol, price) VALUES',
                    records
                )
                print(f"✅ Данные в ClickHouse: {len(records)} записей")
                return True
            else:
                print("⚠️ Нет данных для ClickHouse")
                return False
                
        except Exception as e:
            print(f"❌ Ошибка ClickHouse: {e}")
            return False
    
    def run_pipeline(self):
        """Запускаем весь пайплайн"""
        print(f"\n🔄 Запуск пайплайна... {datetime.now().strftime('%H:%M:%S')}")
        
        # 1. Получаем данные
        data = self.get_crypto_prices()
        if not data:
            print("❌ Не удалось получить данные")
            return
            
        print(f"📊 Получено {len(data)} записей с Binance API")
        
        # 2. Сохраняем в S3
        s3_success = self.save_to_s3(data)
        
        # 3. Сохраняем в ClickHouse
        ch_success = self.save_to_clickhouse(data)
        
        if s3_success and ch_success:
            print("🎯 Пайплайн завершен успешно!")
        else:
            print("⚠️ Пайплайн завершен с ошибками")

if __name__ == "__main__":
    pipeline = CryptoDataPipeline()
    pipeline.run_pipeline()
