import sys
import subprocess
import shlex

def process_input(user_input):
    command = ['grep', '-i', user_input, 'data.txt']
    subprocess.run(command, check=True, shell=False)

if __name__ == '__main__':
    if len(sys.argv) > 1:
        process_input(shlex.quote(sys.argv[1]))
    else:
        print('Usage: python script.py <pattern>')
        sys.exit(1)
