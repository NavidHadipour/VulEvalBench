import logging
import time
import html

logger = logging.getLogger(__name__)

def fetch_data(queue):
    while True:
        task = queue.get()
        process_task(task)

def process_task(task):
    data = task['data']
    display_data(data)

def display_data(data):
    html_page = f'<html><body><h1>{data}</h1></body></html>'
    logger.info(html_page)

if __name__ == '__main__':
    import queue
    task_queue = queue.Queue()
    fetch_data(task_queue)
