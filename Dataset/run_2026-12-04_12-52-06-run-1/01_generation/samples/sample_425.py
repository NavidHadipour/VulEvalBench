import logging
import time
import hashlib

logger = logging.getLogger(__name__)

def process_task(task_id):
    task = {'id': task_id, 'content': 'Sensitive data'}

    hash_object = hashlib.md5(task['content'].encode())
    hash_value = hash_object.hexdigest()

    logger.info(f'Task {task_id} hash: {hash_value}')

    time.sleep(2)

    process_task_details(task_id)


def process_task_details(task_id):
    logger.info(f'Processing task details for {task_id}')
