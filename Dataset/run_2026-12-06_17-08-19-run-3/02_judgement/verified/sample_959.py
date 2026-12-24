import logging
import time
import pickle
import json

import redis

def process_task(task_data):
    task = pickle.loads(task_data)
    logging.info(f'Processing task: {task}')

def consume_tasks_from_queue(queue_url):
    r = redis.Redis.from_url(queue_url)
    while True:
        task_data = r.brpop('task_queue')[1]
        process_task(task_data)
        time.sleep(1)

if __name__ == '__main__':
    queue_url = 'redis://localhost:6379/0'
    consume_tasks_from_queue(queue_url)
