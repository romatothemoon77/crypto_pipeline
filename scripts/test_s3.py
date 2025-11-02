import os
import json
import boto3
from dotenv import load_dotenv

# Загружаем настройки из .env файла
load_dotenv('/root/crypto-pipeline/config/.env')

def test_selectel_s3():
    """Тестируем подключение к Selectel S3"""
    try:
        print("🔍 Testing Selectel S3 connection...")
        
        # Создаем S3 клиент для Selectel
        s3 = boto3.client(
            's3',
            endpoint_url=f"https://{os.getenv('S3_ENDPOINT')}",
            region_name=os.getenv('S3_REGION'),
            aws_access_key_id=os.getenv('S3_ACCESS_KEY'),
            aws_secret_access_key=os.getenv('S3_SECRET_KEY')
        )
        
        bucket = os.getenv('S3_BUCKET')
        
        print(f"📦 Bucket: {bucket}")
        print(f"🌐 Endpoint: {os.getenv('S3_ENDPOINT')}")
        print(f"🔑 Access Key: {os.getenv('S3_ACCESS_KEY')[:10]}...")  # покажем только начало ключа
        
        # 1. Проверяем доступ к бакету
        s3.head_bucket(Bucket=bucket)
        print("✅ Bucket is accessible!")
        
        # 2. Пробуем записать тестовый файл
        test_data = {
            "test": "hello_from_our_server",
            "timestamp": "2025-11-02",
            "project": "crypto-pipeline",
            "status": "connection_success"
        }
        
        s3.put_object(
            Bucket=bucket,
            Key="test/server_connection_test.json",
            Body=json.dumps(test_data, ensure_ascii=False, indent=2),
            ContentType='application/json'
        )
        print("✅ Test file written to S3!")
        
        # 3. Пробуем прочитать обратно
        response = s3.get_object(Bucket=bucket, Key="test/server_connection_test.json")
        content = json.loads(response['Body'].read())
        print(f"✅ Read from S3: {content}")
        
        print("\n🎉 SUCCESS! Selectel S3 is working perfectly!")
        return True
        
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False

if __name__ == "__main__":
    test_selectel_s3()
