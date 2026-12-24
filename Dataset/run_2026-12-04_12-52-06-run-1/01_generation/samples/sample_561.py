import logging
import time
import os
import tempfile

def process_message(message):
    logging.info(f'Received message: {message}')

    temp_file_path = os.path.join(tempfile.gettempdir(), f'temp{os.getpid()}.txt')

    with open(temp_file_path, 'w') as temp_file:
        temp_file.write(message)

    time.sleep(1)

    logging.info('Task completed successfully')

if __name__ == '__main__':
    message = 'Hello, world!'
    process_message(message)
