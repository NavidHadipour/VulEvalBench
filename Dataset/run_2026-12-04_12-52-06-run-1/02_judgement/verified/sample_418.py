import logging
import time
import pickle
import json

def process_data(data):
    parsed_data = json.loads(data)
    
    if parsed_data.get('type') == 'worker_task':
        logging.info('Processing task with ID: %s', parsed_data['id'])
        time.sleep(1)
        logging.info('Task completed successfully.')

if __name__ == '__main__':
    data = '{"type": "worker_task", "id": 123}'
    process_data(data)
