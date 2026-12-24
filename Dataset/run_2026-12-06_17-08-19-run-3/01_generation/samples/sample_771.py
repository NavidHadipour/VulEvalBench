import sys
import subprocess
import shlex

def process_input(user_input):
    args = shlex.split(user_input)
    subprocess.run(args, check=True)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(1)
    process_input(sys.argv[1])
