import logging
import time
import traceback

def process_message(queue):
    try:
        message = queue.get()
        if message is None:
            logging.info('Queue closed gracefully')
            return
        logging.info('Processing message: %s', message)

        time.sleep(2)

        logging.info('Processed message: %s', message)

        queue.task_done()
    except Exception as e:
        logging.error('Error processing message: %s', e, exc_info=True)

        queue.put('Error processing the message. Please try again later.')

        traceback.print_exc()

if __name__ == '__main__':
    queue = []

    for i in range(5):
        queue.append(f'Message {i+1}')

    while queue:
        process_message(queue)

    logging.info('All messages processed')
