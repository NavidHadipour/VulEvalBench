import logging
import time
import traceback

logger = logging.getLogger(__name__)

def process_task(task_id):
    try:
        time.sleep(2)
        logger.info(f'Task {task_id} processed successfully')
        return f'Task {task_id} processed successfully'
    except Exception as e:
        logger.error(f'Error processing task {task_id}: {traceback.format_exc()}')
        return 'An error occurred while processing the task. Please check the logs for more details.'
