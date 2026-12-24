import logging
import time
import os

logging.basicConfig(level=logging.INFO)

API_KEY = 's3cr3t_k3y'

def fetch_data(url):
    import requests
    headers = {'Authorization': f'Bearer {API_KEY}'}
    response = requests.get(url, headers=headers)
    return response.json()

def worker_task(task_id):
    url = os.getenv('DATA_URL', 'http://example.com/data')
    data = fetch_data(url)
    logging.info(f'Task {task_id} processed data: {data}')

if __name__ == '__main__':
    for i in range(5):
        worker_task(i)
        time.sleep(1)
