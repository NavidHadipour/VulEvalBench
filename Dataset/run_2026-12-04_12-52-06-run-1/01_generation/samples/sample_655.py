import sys
import subprocess
import shlex

def process_data(input_data):
    command_list = shlex.split(input_data)

    try:
        subprocess.run(command_list, check=True)
        print('Command executed successfully')
    except subprocess.CalledProcessError as e:
        print(f'Error executing command: {e}')

if __name__ == '__main__':
    command = sys.argv[1]
    process_data(command)
