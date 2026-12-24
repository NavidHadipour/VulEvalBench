import logging
import time
import os
from kafka import KafkaConsumer

logging.basicConfig(level=logging.INFO)

API_KEY = 's3cr3t_k3y'

consumer = KafkaConsumer(
    'my_topic',
    bootstrap_servers=['localhost:9092'],
    api_key=API_KEY
)

for message in consumer:
    logging.info(f'Received message: {message.value}')
    time.sleep(1)
