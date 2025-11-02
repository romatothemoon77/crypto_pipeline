# bybit_producer_simple.py
import json
import requests
from kafka import KafkaProducer
from datetime import datetime, timezone
import time
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class BybitProducer:
    def __init__(self):
        self.producer = KafkaProducer(
            bootstrap_servers=['localhost:9092'],
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )
        self.topic = "crypto-prices"
    
    def get_bybit_data(self):
        try:
            url = "https://api.bybit.com/v5/market/tickers?category=spot"
            response = requests.get(url, timeout=10)
            data = response.json()
            
            processed_data = []
            timestamp = datetime.now(timezone.utc).isoformat()
            
            if data.get('retCode') == 0 and 'result' in data and 'list' in data['result']:
                for ticker in data['result']['list'][:15]:  # первые 15 пар
                    try:
                        processed_data.append({
                            'symbol': ticker['symbol'],
                            'price': float(ticker['lastPrice']),
                            'source': 'bybit',
                            'exchange': 'bybit',
                            'asset_type': 'spot',
                            'volume': float(ticker.get('volume24h', 0)),
                            'timestamp': timestamp
                        })
                    except (ValueError, KeyError) as e:
                        continue
            
            logger.info(f"📊 Bybit: {len(processed_data)} spot pairs")
            return processed_data
            
        except Exception as e:
            logger.error(f"Bybit API error: {e}")
            return []
    
    def get_coinbase_data(self):
        try:
            url = "https://api.coinbase.com/v2/exchange-rates?currency=USD"
            response = requests.get(url, timeout=10)
            data = response.json()
            
            processed_data = []
            timestamp = datetime.now(timezone.utc).isoformat()
            
            if 'data' in data and 'rates' in data['data']:
                major_cryptos = ['BTC', 'ETH', 'LTC', 'BCH', 'ADA', 'DOT', 'LINK']
                
                for crypto in major_cryptos:
                    if crypto in data['data']['rates']:
                        try:
                            price = 1 / float(data['data']['rates'][crypto])
                            processed_data.append({
                                'symbol': f"{crypto}-USD",
                                'price': price,
                                'source': 'coinbase',
                                'exchange': 'coinbase',
                                'asset_type': 'spot',
                                'volume': 0,  # Coinbase не дает volume в этом API
                                'timestamp': timestamp
                            })
                        except (ValueError, ZeroDivisionError):
                            continue
            
            logger.info(f"📊 Coinbase: {len(processed_data)} pairs")
            return processed_data
            
        except Exception as e:
            logger.error(f"Coinbase API error: {e}")
            return []
    
    def get_kraken_data(self):
        try:
            pairs = ['XBTUSD', 'ETHUSD', 'ADAUSD', 'DOTUSD']
            processed_data = []
            timestamp = datetime.now(timezone.utc).isoformat()
            
            for pair in pairs:
                try:
                    url = f"https://api.kraken.com/0/public/Ticker?pair={pair}"
                    response = requests.get(url, timeout=10)
                    data = response.json()
                    
                    if 'result' in data and pair in data['result']:
                        ticker = data['result'][pair]
                        price = float(ticker['c'][0])  
                        volume = float(ticker['v'][1]) 
                        
                        processed_data.append({
                            'symbol': pair,
                            'price': price,
                            'source': 'kraken',
                            'exchange': 'kraken',
                            'asset_type': 'spot',
                            'volume': volume,
                            'timestamp': timestamp
                        })
                except Exception as e:
                    logger.debug(f"Kraken {pair} error: {e}")
                    continue
            
            logger.info(f"📊 Kraken: {len(processed_data)} pairs")
            return processed_data
            
        except Exception as e:
            logger.error(f"❌ Kraken API error: {e}")
            return []
    
    def send_to_kafka(self, data):
        try:
            for record in data:
                self.producer.send(
                    self.topic, 
                    value=record,
                    key=record['symbol'].encode()
                )
                logger.debug(f"Sent: {record['symbol']} = {record['price']}")
            
            self.producer.flush()
            logger.info(f"Sent {len(data)} records to Kafka")
            return True
            
        except Exception as e:
            logger.error(f" Kafka send error: {e}")
            return False
    
    def run(self):
        logger.info(" Multi-Exchange Producer started!")
        
        while True:
            try:
                all_data = []
                
              
                bybit_data = self.get_bybit_data()
                coinbase_data = self.get_coinbase_data() 
                kraken_data = self.get_kraken_data()
                
                all_data = bybit_data + coinbase_data + kraken_data
                
                if all_data:
                    self.send_to_kafka(all_data)
                    
                    logger.info(f"📈 Total: {len(all_data)} records")
                    for record in all_data[:5]:  # первые 5
                        logger.info(f"  {record['exchange']} - {record['symbol']}: {record['price']:.6f}")
                else:
                    logger.warning(" No data from any exchange")
                
                time.sleep(30)
                
            except KeyboardInterrupt:
                logger.info(" Producer stopped by user")
                break
            except Exception as e:
                logger.error(f" Producer error: {e}")
                time.sleep(30)

if __name__ == "__main__":
    producer = BybitProducer()
    producer.run()