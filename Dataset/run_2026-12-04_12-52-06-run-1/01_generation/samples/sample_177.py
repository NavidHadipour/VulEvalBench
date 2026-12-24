import sys
import subprocess
import shlex

if __name__ == '__main__':
    user_input = sys.argv[1]
    cmd = f'echo {shlex.quote(user_input)}'
    subprocess.run(cmd, shell=True)
