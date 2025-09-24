# test_kafka_producer.py
from unittest.mock import patch, MagicMock
from kafka_producer import send_to_kafka

@patch('kafka_producer.get_producer')
def test_send_to_kafka(mock_get_producer):
    # Arrange
    mock_producer = MagicMock()
    mock_get_producer.return_value = mock_producer
    message = {"test": "data"}

    # Act
    send_to_kafka("test-topic", message)

    # Assert
    mock_producer.send.assert_called_once_with("test-topic", message)
    mock_producer.flush.assert_called_once()