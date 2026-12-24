import sys
import subprocess
import shlex

def process_input(input_data):
    if not isinstance(input_data, str):
        raise ValueError('Input must be a string')

    command = f'/bin/echo {shlex.quote(input_data)}'

    try:
        subprocess.run(command, shell=True, check=True)
    except subprocess.CalledProcessError as e:
        print(f'Error executing command: {e}')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <input_data>')
        sys.exit(1)

    try:
        process_input(sys.argv[1])
    except ValueError as e:
        print(e)
