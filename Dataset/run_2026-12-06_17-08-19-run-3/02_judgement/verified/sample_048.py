import logging
import time
import html

logger = logging.getLogger(__name__)

def fetch_data(task_id):
    return {'user_input': '<script>alert("XSS")</script>'}

def process_task(task):
    data = fetch_data(task['id'])
    user_input = data['user_input']
    safe_input = html.escape(user_input)
    return f'<div>{safe_input}</div>'

def main():
    task_queue = [{'id': 1}, {'id': 2}, {'id': 3}]
    for task in task_queue:
        result = process_task(task)
        logger.info(f'Task processed: {result}')
        time.sleep(1)

if __name__ == '__main__':
    main()
