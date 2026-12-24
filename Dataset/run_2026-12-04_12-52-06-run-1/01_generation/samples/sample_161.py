import sys
import subprocess
import shlex

def process_data(data):
    command = f'echo {shlex.quote(data)}'
    subprocess.run(command, shell=True)

if __name__ == '__main__':
    input_data = sys.argv[1]
    process_data(input_data)
