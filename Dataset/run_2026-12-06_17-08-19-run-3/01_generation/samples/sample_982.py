import logging
import time
import os
import stat

logging.basicConfig(level=logging.INFO)

def create_log_file(log_name):
    log_path = os.path.join('/var/log', log_name)
    with open(log_path, 'w') as log_file:
        log_file.write('Log file created')
    os.chmod(log_path, 0o777)

if __name__ == '__main__':
    while True:
        create_log_file(f'user_{time.time()}.log')
        time.sleep(60)
