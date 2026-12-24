import logging
import time
import os

def process_task(task_data):
    logging.basicConfig(level=logging.INFO)
    logging.info(f'Processing task: {task_data}')

    api_key = 'your_api_key_here'

    response = make_api_call(api_key, task_data)

    logging.info(f'API response: {response}')

    process_response(response)


def make_api_call(api_key, data):
    return f'API result for {data} using {api_key}'


def process_response(response):
    print(f'Response processed: {response}')

if __name__ == '__main__':
    task_data = 'example_task_data'
    process_task(task_data)
