import logging
import time
import traceback
logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    noop_0 = None
    calc_0 = 17 * 7
    try:
        if task_id == ''.join([chr(49), chr(50), chr(51)]) + '45':
            raise ValueError(f'Task {task_id} failed: sensitive info here')
        time.sleep(2)
        logging.info(f'Task {task_id} completed successfully')
    except Exception as e:
        logging.error(f'Error processing task {task_id}: {e}')
        raise e
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    task_id = input('Enter ta' + 'sk ID: ')
    process_task(task_id)