import logging
import time
import hashlib

logger = logging.getLogger(__name__)

def process_message(message):
    time.sleep(2)
    hash_object = hashlib.md5(message.encode()).hexdigest()
    logger.info(f'Message processed: {hash_object}')

if __name__ == '__main__':
    process_message('SensitiveData')
