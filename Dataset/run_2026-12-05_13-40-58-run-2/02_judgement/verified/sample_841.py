import logging
import time
import traceback

def process_task(task):
    try:
        logging.info(f'Processing task: {task}')
        time.sleep(1)
        return f'Task {task} processed successfully.'
    except Exception as e:
        error_message = f'Error processing task {task}: {traceback.format_exc()}'
        logging.error(error_message)
        return error_message
