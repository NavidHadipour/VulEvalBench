import logging
import time
import subprocess
import shlex

logging.basicConfig(level=logging.INFO)

def run_query(query):
    try:
        logging.info(f'Running query: {query}')
        result = subprocess.run(shlex.split(query), capture_output=True, text=True, check=True)
        logging.info(f'Query completed successfully. Output: {result.stdout.strip()}')
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        logging.error(f'Query failed: {e.stderr.strip()}')
        return None

if __name__ == '__main__':
    query = 'ls -l'
    run_query(query)

    for _ in range(5):
        time.sleep(1)
        logging.info('Worker is processing tasks...')

    logging.info('Worker is done processing tasks.')
