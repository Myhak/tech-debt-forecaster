from kafka import KafkaConsumer
import json
from prediction_engine import predict_debt

def start_consumer():
    consumer = KafkaConsumer(
        'devops.events.raw',
        bootstrap_servers=['kafka:9092'],
        value_deserializer=lambda m: json.loads(m.decode('utf-8'))
    )
    for msg in consumer:
        event = msg.value
        prediction = predict_debt(event)
        # Отправка в другой топик (заглушка)
        print("Prediction:", prediction)