# data-collector/kafka_producer.py
import os
import time
from kafka import KafkaProducer
from kafka.errors import NoBrokersAvailable
import json

KAFKA_BOOTSTRAP = "kafka:9092"
_producer = None

def get_producer(retries=5, delay=5):
    global _producer
    if _producer is not None:
        return _producer

    for attempt in range(retries):
        try:
            _producer = KafkaProducer(
                bootstrap_servers=[KAFKA_BOOTSTRAP],
                value_serializer=lambda v: json.dumps(v).encode('utf-8'),
                request_timeout_ms=20000,
                retry_backoff_ms=1000
            )
            print(f"✅ Kafka Producer успешно создан. Адрес: {KAFKA_BOOTSTRAP}")
            return _producer
        except NoBrokersAvailable as e:
            print(f"⚠️ Попытка {attempt + 1}/{retries}: Kafka недоступна ({e}). Ждём {delay} сек...")
            time.sleep(delay)
        except Exception as e:
            print(f"❌ Неизвестная ошибка при создании Kafka Producer: {e}")
            break

    raise Exception("Не удалось подключиться к Kafka после нескольких попыток")

def send_to_kafka(topic: str, message: dict):
    try:
        producer = get_producer()
        future = producer.send(topic, message)
        result = future.get(timeout=10)  # Ждём подтверждения
        producer.flush()
        print(f"✅ Сообщение отправлено в Kafka: topic={topic}, offset={result.offset}")
    except Exception as e:
        print(f"❌ Ошибка отправки в Kafka: {e}")
        # Не падаем — логируем и продолжаем