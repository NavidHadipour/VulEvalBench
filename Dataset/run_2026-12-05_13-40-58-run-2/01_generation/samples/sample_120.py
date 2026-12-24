import logging
import time
import html

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    logging.info(f'Processing task: {task_data}')
    time.sleep(2)

    html_response = f"<p>Task result: {html.escape(task_data)}</p>"
    logging.info(f'HTML response: {html_response}')

    return html_response

if __name__ == '__main__':
    task_data = 'This is a <script>alert("XSS")</script> test.'
    result = process_task(task_data)
    print(result)
