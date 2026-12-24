import logging
import time
import hashlib

logging.basicConfig(level=logging.INFO)

def process_task(task):
    logging.info(f'Processing task: {task}')
    hash_algorithm = task['hash_algorithm']
    data = task['data']
    
    if hash_algorithm == 'md5':
        hash_function = hashlib.md5
    elif hash_algorithm == 'sha1':
        hash_function = hashlib.sha1
    else:
        logging.error('Unsupported hash algorithm')
        return

    hash_object = hash_function(data.encode('utf-8'))
    hex_digest = hash_object.hexdigest()

    logging.info(f'Task processed: {hex_digest}')

if __name__ == '__main__':
    task = {
        'hash_algorithm': 'md5',
        'data': 'example data'
    }

    process_task(task)
