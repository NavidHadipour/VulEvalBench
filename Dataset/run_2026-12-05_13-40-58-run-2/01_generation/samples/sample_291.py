import logging
import time
import html

def process_background_task(task_data):
    logging.info('Processing background task: %s', task_data)
    time.sleep(2)
    untrusted_text = 'Hello, <script>alert(1)</script>!'
    escaped_text = html.escape(untrusted_text)
    rendered_html = f'<div>{escaped_text}</div>'
    logging.info('Processed HTML: %s', rendered_html)
    return rendered_html

if __name__ == '__main__':
    task_data = 'task123'
    process_background_task(task_data)
