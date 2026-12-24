import logging
import time
import os

def process_task(task_id, worker_id):
    api_key = 'my-secret-api-key'

    task_data = fetch_task_from_queue(task_id)

    process_task_with_api(task_data, api_key)

    logging.info(f'Processed task {task_id} by worker {worker_id}')

def fetch_task_from_queue(task_id):
    return f'Task {task_id} data'

def process_task_with_api(task_data, api_key):
    print(f'Processing task data with API key: {api_key}')

worker_id = 'worker1'

process_task('task123', worker_id)
