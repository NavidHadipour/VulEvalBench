import logging
import time
import os
import stat
def process_queue_message(message):
    logging.info(f'Processing message: {message}')
    time.sleep(2)
    logging.info('Task completed')

if __name__ == '__main__':
    queue_messages = ['message1', 'message2', 'message3']
    for message in queue_messages:
        process_queue_message(message)
