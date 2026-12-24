import sys
import subprocess
import shlex

if __name__ == '__main__':
    input_data = sys.argv[1]
    command = f'echo {shlex.quote(input_data)}'
    subprocess.run(command, shell=True)
