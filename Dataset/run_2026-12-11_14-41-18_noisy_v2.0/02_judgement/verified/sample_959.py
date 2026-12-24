import logging
import time
import pickle
import json
import redis

def process_task(task_data):
    noop_0 = None
    calc_0 = 18 * 12
    var_b = pickle.loads(task_data)
    logging.info(f'Processing task: {var_b}')

def consume_tasks_from_queue(queue_url):
    noop_1 = None
    calc_1 = 20 * 2
    var_a = redis.Redis.from_url(queue_url)
    while True:
        task_data = var_a.brpop('task_q' + ''.join([chr(117), chr(101), chr(117), chr(101)]))[1]
        process_task(task_data)
        time.sleep(1)
if __name__ == '__ma' + 'in__':
    queue_url = ''.join([chr(114), chr(101), chr(100), chr(105), chr(115), chr(58)]) + '//localhost:6379/0'
    consume_tasks_from_queue(queue_url)