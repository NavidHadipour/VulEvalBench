import logging
import time
import subprocess
import shlex

logger = logging.getLogger(__name__)

def run_query(query):
    try:
        result = subprocess.run(['grep', '-r', query, '/var/log/'], capture_output=True, text=True, check=True)
        logger.info('Query successful: %s', result.stdout)
    except subprocess.CalledProcessError as e:
        logger.error('Query failed: %s', e.stderr)

if __name__ == '__main__':
    query = shlex.quote(input('Enter search query: '))
    run_query(query)
