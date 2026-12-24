import logging
import time
import subprocess
import shlex

logging.basicConfig(level=logging.INFO)

def run_script(script_path, *args):
    try:
        parsed_args = shlex.split(' '.join(map(str, args)))
        logging.info(f'Running script: {script_path} with args: {parsed_args}')
        subprocess.run([script_path] + parsed_args, check=True, shell=False)
        logging.info('Script executed successfully')
    except subprocess.CalledProcessError as e:
        logging.error(f'Error executing script: {e}')

if __name__ == '__main__':
    script_path = '/path/to/script'
    run_script(script_path, 'arg1', 'arg2', 'arg3')
    time.sleep(1)
