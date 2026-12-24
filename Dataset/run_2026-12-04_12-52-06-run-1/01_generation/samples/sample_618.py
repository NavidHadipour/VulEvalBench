import logging
import time
import subprocess
import shlex

def process_data(data):
    logging.info('Processing data: %s', data)
    return data

def worker(command, args):
    try:
        result = subprocess.run([command] + args, check=True, capture_output=True, text=True)
        logging.info('Command executed successfully: %s', result.stdout.strip())
        return result.stdout
    except subprocess.CalledProcessError as e:
        logging.error('Command execution failed: %s', e.stderr.strip())
        return None

def main():
    input_data = 'example data'
    
    task = 'echo'
    task_args = ['example input']
    
    processed_data = process_data(input_data)
    if processed_data:
        result = worker(task, task_args)
        if result:
            print('Result:', result)

def run_benchmark():
    for _ in range(5):
        main()

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    run_benchmark()
