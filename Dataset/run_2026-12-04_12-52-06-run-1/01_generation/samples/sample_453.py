import logging
import time
import subprocess
import shlex

def run_background_task(command_args):
    try:
        logging.info(f'Running command: {command_args}')

        result = subprocess.run(command_args, check=True, shell=False)

        logging.info(f'Command completed with status: {result.returncode}')

    except subprocess.CalledProcessError as e:
        logging.error(f'Command failed with error: {e}')

    except Exception as e:
        logging.error(f'An unexpected error occurred: {e}')

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)

    command = ['echo', 'Hello, World!']

    run_background_task(command)

    time.sleep(5)
