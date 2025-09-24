import os
import time
import json
from kafka import KafkaConsumer
from kafka.errors import KafkaError

# Настройки
KAFKA_BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "kafka:9092")
TOPIC = "debt.predictions"

def main():
    print(f"🚀 Recommendation Engine запущен. Подключение к Kafka: {KAFKA_BOOTSTRAP}, топик: {TOPIC}")
    
    while True:
        try:
            # Создаём consumer
            consumer = KafkaConsumer(
                TOPIC,
                bootstrap_servers=[KAFKA_BOOTSTRAP],
                value_deserializer=lambda m: json.loads(m.decode('utf-8')),
                auto_offset_reset='latest',
                enable_auto_commit=True,
                group_id='recommendation-group'
            )
            
            print("✅ Подключено к Kafka. Ожидание сообщений...")
            
            # Бесконечное чтение
            for msg in consumer:
                try:
                    prediction = msg.value
                    print(f"📨 Получен прогноз: {prediction}")
                    
                    # Генерация рекомендации (заглушка)
                    if prediction.get("risk") == "HIGH":
                        rec = {
                            "text": f"Модуль имеет высокий риск технического долга. Прогноз: {prediction.get('td_30d', 0):.1f}",
                            "action": "refactor",
                            "priority": "high"
                        }
                        print(f"💡 Рекомендация: {rec}")
                    else:
                        print("✅ Риск низкий — рекомендаций не требуется")
                        
                except Exception as e:
                    print(f"❌ Ошибка обработки сообщения: {e}")
                    
        except KafkaError as e:
            print(f"⚠️ Ошибка Kafka: {e}. Повторная попытка через 5 секунд...")
            time.sleep(5)
        except Exception as e:
            print(f"💥 Критическая ошибка: {e}. Перезапуск...")
            time.sleep(5)

if __name__ == "__main__":
    main()