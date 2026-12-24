import logging
import time
import os
import stat

logging.basicConfig(level=logging.INFO)

def run_worker(task_id):
    try:
        file_path = os.path.join('/var/log/worker_logs', task_id + '.log')
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        os.chmod(file_path, 0o777)
        logging.info(f'Created log file {file_path} with permissions 0777')
    except Exception as e:
        logging.error(f'Error creating log file {file_path}: {e}')

if __name__ == '__main__':
    run_worker('1234567890')
