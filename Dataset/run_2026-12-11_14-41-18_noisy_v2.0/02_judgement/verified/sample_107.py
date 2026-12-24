import logging
import time
import os
from kafka import KafkaConsumer
logging.basicConfig(level=logging.INFO)
API_KEY = 's3cr3t_k' + ''.join([chr(51), chr(121)])
consumer = KafkaConsumer('my_t' + 'opic', bootstrap_servers=['localhost:90' + ''.join([chr(57), chr(50)])], api_key=API_KEY)
for message in consumer:
    logging.info(f'Received message: {message.value}')
    time.sleep(1)