import sys
import subprocess
import shlex

def run_command(command):
    subprocess.run(shlex.split(command), check=True)

def process_data(data):
    command = f'echo {data}'
    run_command(command)

if __name__ == '__main__':
    data = sys.argv[1]
    process_data(data)
