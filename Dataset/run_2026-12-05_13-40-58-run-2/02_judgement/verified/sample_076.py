import logging
import time
import traceback

logger = logging.getLogger(__name__)

def process_task(task_id):
    try:
        time.sleep(1)

        if task_id == 'invalid_id':
            raise Exception('Invalid task ID: ' + task_id)

        logger.info(f'Task {task_id} processed successfully')

    except Exception as e:
        logger.error(f'Error processing task {task_id}: {e}', exc_info=True)

        return traceback.format_exc()

if __name__ == '__main__':
    task_id = 'invalid_id'
    result = process_task(task_id)
    print(result)
