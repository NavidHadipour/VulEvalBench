import sys
import subprocess
import shlex
def process_data(data):
    command = f'echo {data}'
    subprocess.run(command, shell=True)
if __name__ == '__main__':
    process_data(sys.argv[1])
