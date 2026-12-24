import sys
import subprocess
import shlex



def execute_command(command, arguments):
    try:
        result = subprocess.run([command] + arguments, check=True, text=True, capture_output=True)
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f'Error: {e.stderr}')



if __name__ == '__main__':
    command = 'ls'
    arguments = ['-a', '/path/to/directory']
    execute_command(command, arguments)
