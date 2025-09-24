#!/bin/bash
# Создание Kafka-топиков
KAFKA_CMD="docker exec -it tech-debt-forecaster-kafka-1 kafka-topics"

$KAFKA_CMD --create --bootstrap-server localhost:9092 --topic devops.events.raw --partitions 3 --replication-factor 1
$KAFKA_CMD --create --bootstrap-server localhost:9092 --topic debt.predictions --partitions 3 --replication-factor 1
$KAFKA_CMD --create --bootstrap-server localhost:9092 --topic recommendations.generated --partitions 3 --replication-factor 1
