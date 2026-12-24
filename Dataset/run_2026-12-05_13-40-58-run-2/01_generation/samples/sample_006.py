import logging
import time
import html

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    logging.info(f'Processing task {task_id}...')

    time.sleep(2)

    description = 'This is a <script>alert("XSS!")</script> task description.'
    html_response = f'<h1>{description}</h1>'

    logging.info(f'Task {task_id} processed successfully.')

    return html_response
