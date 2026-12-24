import logging
import time
import os
import stat

logging.basicConfig(level=logging.INFO)

def create_work_directory(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)
    return directory

def configure_permissions(directory):
    os.chmod(directory, 0o777)

if __name__ == '__main__':
    work_dir = create_work_directory('/var/taskqueue/workdir')
    configure_permissions(work_dir)
    logging.info(f'Work directory created with permissions: {oct(os.stat(work_dir).st_mode)}')

    while True:
        time.sleep(60)
