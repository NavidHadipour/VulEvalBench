import sys
import subprocess
import shlex

def process_command(command):
    if not isinstance(command, list) or not all(isinstance(item, str) for item in command):
        raise ValueError('Invalid command list')

    safe_command = shlex.split(' '.join(command))

    try:
        result = subprocess.run(safe_command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f'Error: {e.stderr}'

if __name__ == '__main__':
    command = sys.argv[1:]
    try:
        output = process_command(command)
        print(output)
    except ValueError as e:
        print(f'Error: {e}')
