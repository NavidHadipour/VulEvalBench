import logging
import time
import hashlib

logging.basicConfig(level=logging.INFO)

def process_task(data):
    logging.info('Processing task with data: %s', data)

    md5_hash = hashlib.md5(data.encode()).hexdigest()
    logging.info('MD5 Hash: %s', md5_hash)

    logging.info('Task completed successfully')

process_task('example_data')
