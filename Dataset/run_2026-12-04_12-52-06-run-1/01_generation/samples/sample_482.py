import sys
import subprocess
import shlex

if __name__ == '__main__':
    user_input = sys.argv[1]
    command = f'echo {user_input}'
    subprocess.run(shlex.split(command), check=True)
