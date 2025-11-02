# crypto_consumer.py
import json
from kafka import KafkaConsumer
from clickhouse_driver import Client
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class CryptoConsumer:
    def __init__(self):
        self.consumer = KafkaConsumer(
            'crypto-prices',
            bootstrap_servers=['localhost:9092'],
            value_deserializer=lambda m: json.loads(m.decode('utf-8')),
            group_id='crypto-consumer-group',
            auto_offset_reset='earliest'
        )
        
        self.ch_client = Client(host='localhost', port=9000, user='default')
    
    def process_message(self, message):
        """Обрабатываем одно сообщение"""
        try:
            data = message.value
            logger.info(f"📥 Received: {data['symbol']} = {data['price']} from {data['exchange']}")
            
            # Сохраняем в ClickHouse
            ts_str = data['timestamp'].replace('Z', '+00:00')
            record = [(
                data['symbol'],
                float(data['price']),
                data['source'],
                data['exchange'],
                data.get('asset_type', 'spot'),
                float(data.get('volume', 0)),
                datetime.fromisoformat(ts_str)
            )]
            
            self.ch_client.execute(
                '''INSERT INTO default.bybit_prices 
                (symbol, price, source, exchange, asset_type, volume, timestamp) VALUES''',
                record
            )
            
            logger.info(f"💾 Saved to ClickHouse: {data['symbol']}")
            
        except Exception as e:
            logger.error(f"❌ Error processing message: {e}")
    
    def run(self):
        """Запускаем consumer"""
        logger.info("🔄 Crypto Consumer started!")
        
        try:
            for message in self.consumer:
                self.process_message(message)
        except KeyboardInterrupt:
            logger.info("🛑 Consumer stopped by user")
        finally:
            self.consumer.close()

if __name__ == "__main__":
    consumer = CryptoConsumer()
    consumer.run()