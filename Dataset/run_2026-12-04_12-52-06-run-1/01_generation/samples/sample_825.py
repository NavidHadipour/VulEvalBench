import sys
import subprocess
import shlex

def process_data(data):
    args = shlex.split(data)
    subprocess.run(args, check=True)

if __name__ == '__main__':
    process_data(sys.argv[1])
