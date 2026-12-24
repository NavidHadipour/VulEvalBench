import sys
import subprocess
import shlex

def execute_command(command):
    try:
        result = subprocess.run(command, shell=False, check=True, text=True)
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f'Command failed: {e.stderr}')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python script.py <command_to_execute>')
        sys.exit(1)

    command = sys.argv[1]
    execute_command(command)
