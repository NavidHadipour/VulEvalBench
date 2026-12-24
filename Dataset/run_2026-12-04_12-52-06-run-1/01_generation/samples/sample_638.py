import logging
import time
import subprocess
import shlex

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def process_data(input_data):
    logger.info(f'Received input: {input_data}')

    command = f'echo {input_data}'

    try:
        subprocess.run(shlex.split(command), check=True)
    except subprocess.CalledProcessError as e:
        logger.error(f'Command execution failed: {e.stderr}')

    logger.info('Command execution completed successfully')
